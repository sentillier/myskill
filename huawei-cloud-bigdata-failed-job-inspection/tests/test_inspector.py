"""离线回归测试。

覆盖：凭证加载、脱敏、fallback 顺序、配置校验、报告装配、去重排序、plan 模式。
待补齐：空响应、截断、403、leak scan（P0）。
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, Mock
import unittest.mock as mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from common.credentials import (
    load_credentials, redact, Credentials,
    profile_exists, resolve_credentials, CredentialConfigError,
)
from common.config import validate_config, load_config
from common.fallback import execute_with_fallback, ExecutionMeta
from common.fields import value
from normalize import anomaly, _iso, _duration, SEVERITY
from report import build_report, plan_document
from api.dataarts import task_overview, job_instances
from inspect_failed_jobs import main as inspection_main
from inspectors.dataarts import inspect as inspect_dataarts


class TestCredentials(unittest.TestCase):
    def test_load_first_complete_pair_wins(self):
        env = {"HUAWEICLOUD_SDK_AK": "ak1", "HUAWEICLOUD_SDK_SK": "sk1",
               "HW_ACCESS_KEY": "ak2", "HW_SECRET_KEY": "sk2"}
        c = load_credentials(env)
        self.assertEqual(c.ak, "ak1")
        self.assertTrue(c.complete)

    def test_load_fallback_to_second_pair(self):
        env = {"HW_ACCESS_KEY": "ak2", "HW_SECRET_KEY": "sk2"}
        c = load_credentials(env)
        self.assertEqual(c.ak, "ak2")

    def test_load_none_when_missing(self):
        self.assertIsNone(load_credentials({}))

    def test_token_picked_up(self):
        env = {"HUAWEICLOUD_SDK_AK": "ak", "HUAWEICLOUD_SDK_SK": "sk",
               "HUAWEICLOUD_SDK_SECURITY_TOKEN": "tok"}
        c = load_credentials(env)
        self.assertEqual(c.token, "tok")

    def test_redact_replaces_secrets(self):
        creds = Credentials(ak="AKIA12345678", sk="sksecret123456")
        out = redact("my key is AKIA12345678 here", creds)
        self.assertNotIn("AKIA12345678", out)
        self.assertIn("****", out)

    def test_credentials_source_field(self):
        c = Credentials(ak="a", sk="s", source="profile:default")
        self.assertEqual(c.source, "profile:default")
        self.assertTrue(c.complete)


def _fake_proc(stdout="", returncode=0, stderr=""):
    import subprocess
    return subprocess.CompletedProcess(args=[], returncode=returncode, stdout=stdout, stderr=stderr)


class TestProfileCredentials(unittest.TestCase):
    """G2: KooCLI profile 存在性检测。"""

    @patch("common.credentials.subprocess.run")
    def test_g2_profile_exists_true_with_masked_ak(self, mock_run):
        mock_run.return_value = _fake_proc(
            stdout='{"accessKeyId":"HPU****1JM","secretAccessKey":"****"}'
        )
        self.assertTrue(profile_exists("default"))

    @patch("common.credentials.subprocess.run")
    def test_g2_profile_exists_false_on_nonzero(self, mock_run):
        mock_run.return_value = _fake_proc(returncode=1, stderr="nope")
        self.assertFalse(profile_exists("nope"))

    @patch("common.credentials.subprocess.run")
    def test_g2_profile_exists_false_on_empty_ak(self, mock_run):
        mock_run.return_value = _fake_proc(stdout='{"access-key":"","secret-key":""}')
        self.assertFalse(profile_exists("empty"))

    @patch("common.credentials.subprocess.run")
    def test_g2_profile_exists_false_on_timeout(self, mock_run):
        import subprocess
        mock_run.side_effect = subprocess.TimeoutExpired(cmd="hcloud", timeout=10)
        self.assertFalse(profile_exists("slow"))


class TestKoocliProfileName(unittest.TestCase):
    @mock.patch("common.koocli.subprocess.run")
    def test_configure_language_sets_cn_without_readback(self, mock_run):
        from common.koocli import configure_cli_language
        mock_run.return_value = mock.Mock(returncode=0, stdout="", stderr="")

        configure_cli_language()

        mock_run.assert_called_once()
        self.assertEqual(
            mock_run.call_args.args[0],
            ["hcloud", "configure", "set", "--cli-lang=cn"],
        )
        self.assertNotIn("show", mock_run.call_args.args[0])

    @mock.patch("common.koocli.subprocess.run")
    def test_configure_language_failure_is_fatal(self, mock_run):
        from common.koocli import configure_cli_language
        mock_run.return_value = mock.Mock(
            returncode=1, stdout="", stderr="configuration failed"
        )

        with self.assertRaisesRegex(RuntimeError, "configuration failed"):
            configure_cli_language()

    @mock.patch("common.koocli.subprocess.run")
    def test_run_koocli_with_profile_name_when_creds_none(self, mock_run):
        from common.koocli import run_koocli
        mock_run.return_value = mock.Mock(returncode=0, stdout="{}", stderr="")
        run_koocli(["DataArtsStudio", "ListFactoryTaskOverview"], creds=None,
                   region="cn-east-3", profile_name="mb")
        cmd = mock_run.call_args[0][0]
        self.assertIn("--cli-profile=mb", cmd)

    @mock.patch("common.koocli.subprocess.run")
    def test_run_koocli_no_profile_arg_when_both_none(self, mock_run):
        from common.koocli import run_koocli
        mock_run.return_value = mock.Mock(returncode=0, stdout="{}", stderr="")
        run_koocli(["DataArtsStudio", "ListFactoryTaskOverview"], creds=None,
                   region="cn-east-3", profile_name=None)
        cmd = mock_run.call_args[0][0]
        self.assertFalse(any(a.startswith("--cli-profile") for a in cmd))

    def test_hcloud_environment_no_injection_when_creds_none(self):
        from common.koocli import hcloud_environment
        with mock.patch.dict(os.environ, {}, clear=True):
            env = hcloud_environment(None)
        self.assertNotIn("HUAWEICLOUD_SDK_AK", env)
        self.assertNotIn("HUAWEICLOUD_SDK_SK", env)


class TestResolveCredentials(unittest.TestCase):
    """G3: 统一入口 env 优先，profile-only 走 koocli 通道。"""

    @patch("common.credentials.profile_exists", return_value=True)
    def test_env_wins_with_all_channels(self, _mock):
        env = {"HUAWEICLOUD_SDK_AK": "AKENV", "HUAWEICLOUD_SDK_SK": "SKENV"}
        creds, source, channels = resolve_credentials(profile="default", env=env)
        self.assertEqual(creds.ak, "AKENV")
        self.assertEqual(source, "env")
        self.assertEqual(channels, {"koocli", "sdk", "api"})

    @patch("common.credentials.profile_exists", return_value=False)
    def test_fallback_to_env_when_profile_absent(self, _mock):
        env = {"HUAWEICLOUD_SDK_AK": "AKENV", "HUAWEICLOUD_SDK_SK": "SKENV"}
        creds, source, channels = resolve_credentials(profile="default", env=env)
        self.assertEqual(creds.ak, "AKENV")
        self.assertEqual(source, "env")
        self.assertEqual(channels, {"koocli", "sdk", "api"})

    @patch("common.credentials.profile_exists", return_value=True)
    def test_profile_only_koocli_channel(self, _mock):
        creds, source, channels = resolve_credentials(profile="default", env={})
        self.assertIsNone(creds)
        self.assertEqual(source, "profile:default")
        self.assertEqual(channels, {"koocli"})

    @patch("common.credentials.profile_exists", return_value=False)
    def test_missing_no_channels(self, _mock):
        creds, source, channels = resolve_credentials(profile="default", env={})
        self.assertIsNone(creds)
        self.assertEqual(source, "missing")
        self.assertEqual(channels, set())

    def test_env_only_when_no_profile(self):
        env = {"HUAWEICLOUD_SDK_AK": "AKENV", "HUAWEICLOUD_SDK_SK": "SKENV"}
        creds, source, channels = resolve_credentials(profile=None, env=env)
        self.assertEqual(creds.ak, "AKENV")
        self.assertEqual(source, "env")
        self.assertEqual(channels, {"koocli", "sdk", "api"})

    @patch("common.credentials.profile_exists", return_value=True)
    def test_prefer_profile_false_skips_profile(self, mock_pe):
        env = {"HUAWEICLOUD_SDK_AK": "AKENV", "HUAWEICLOUD_SDK_SK": "SKENV"}
        creds, source, channels = resolve_credentials(profile="default", env=env, prefer_profile=False)
        self.assertEqual(creds.ak, "AKENV")
        self.assertEqual(source, "env")
        self.assertEqual(channels, {"koocli", "sdk", "api"})
        mock_pe.assert_not_called()


class TestConfig(unittest.TestCase):
    BASE = {"region": "cn-north-4", "project_id": "pid",
            "mrs_cluster_ids": ["c1"], "start_ms": 1000, "end_ms": 2000}

    def test_valid_config(self):
        c = validate_config(self.BASE)
        self.assertEqual(c.region, "cn-north-4")

    def test_missing_region(self):
        d = dict(self.BASE); del d["region"]
        with self.assertRaises(ValueError):
            validate_config(d)

    def test_no_source_raises(self):
        d = dict(self.BASE); del d["mrs_cluster_ids"]
        with self.assertRaises(ValueError):
            validate_config(d)

    def test_window_too_large(self):
        d = dict(self.BASE); d["end_ms"] = d["start_ms"] + 32 * 86400000
        with self.assertRaises(ValueError):
            validate_config(d)

    def test_end_before_start(self):
        d = dict(self.BASE); d["end_ms"] = 500
        with self.assertRaises(ValueError):
            validate_config(d)

    def test_endpoint_must_be_https(self):
        d = dict(self.BASE); d["endpoints"] = {"mrs": "http://insecure"}
        with self.assertRaises(ValueError):
            validate_config(d)


class TestFallback(unittest.TestCase):
    _ALL = {"koocli", "sdk", "api"}

    def test_auto_koocli_first_success(self):
        payload, meta = execute_with_fallback(
            "op", "auto", Credentials("a", "s"),
            koocli_fn=lambda: {"ok": True},
            available_channels=self._ALL,
        )
        self.assertEqual(payload, {"ok": True})
        self.assertTrue(meta.ok)
        self.assertEqual(meta.channel, "koocli")

    def test_auto_falls_through_on_error(self):
        def boom(): raise RuntimeError("nope")
        payload, meta = execute_with_fallback(
            "op", "auto", Credentials("a", "s"),
            koocli_fn=boom, sdk_fn=lambda: {"ok": True},
            available_channels=self._ALL,
        )
        self.assertTrue(meta.ok)
        self.assertEqual(meta.channel, "sdk")

    def test_all_fail_marks_incomplete(self):
        def boom(): raise RuntimeError("nope")
        payload, meta = execute_with_fallback(
            "op", "auto", Credentials("a", "s"),
            koocli_fn=boom, sdk_fn=boom, api_fn=boom,
            available_channels=self._ALL,
        )
        self.assertIsNone(payload)
        self.assertTrue(meta.incomplete)
        self.assertFalse(meta.ok)

    def test_single_channel_only(self):
        payload, meta = execute_with_fallback(
            "op", "koocli", Credentials("a", "s"),
            koocli_fn=lambda: 1, sdk_fn=lambda: 2,
            available_channels=self._ALL,
        )
        self.assertEqual(payload, 1)
        self.assertEqual(meta.channel, "koocli")

    def test_sdk_channel_unavailable_raises(self):
        with self.assertRaises(CredentialConfigError):
            execute_with_fallback(
                "op", "sdk", Credentials("a", "s"),
                sdk_fn=lambda: 1,
                available_channels={"koocli"},
            )

    def test_auto_skips_unavailable_channels(self):
        payload, meta = execute_with_fallback(
            "op", "auto", Credentials("a", "s"),
            koocli_fn=lambda: {"ok": True}, sdk_fn=lambda: {"no": True},
            available_channels={"koocli"},
        )
        self.assertEqual(payload, {"ok": True})
        self.assertEqual(meta.channel, "koocli")

    def test_auto_empty_channels_raises(self):
        with self.assertRaises(CredentialConfigError):
            execute_with_fallback(
                "op", "auto", Credentials("a", "s"),
                koocli_fn=lambda: 1,
                available_channels=set(),
            )

    def test_koocli_only_with_none_creds(self):
        payload, meta = execute_with_fallback(
            "op", "koocli", None,
            koocli_fn=lambda: {"ok": True},
            available_channels={"koocli"},
        )
        self.assertEqual(payload, {"ok": True})
        self.assertTrue(meta.ok)


class TestNormalize(unittest.TestCase):
    def test_iso_shanghai(self):
        self.assertEqual(_iso(1785081600000), "2026-07-27T00:00:00+08:00")

    def test_iso_none(self):
        self.assertIsNone(_iso(0))
        self.assertIsNone(_iso(None))

    def test_duration(self):
        self.assertEqual(_duration(1000, 2000), 1000)
        self.assertEqual(_duration(2000, 1000), 0)
        self.assertEqual(_duration(None, 1000), 0)

    def test_anomaly_allowlist_only(self):
        a = anomaly("MRS", "c1", "job", "r1", "FAILED", 1000, 2000, "D-04")
        allowed = {"service","resource_scope","job_name","record_id","status",
                   "severity","start_time_ms","start_time_asia_shanghai",
                   "end_time_ms","end_time_asia_shanghai","duration_ms","diagnosis_route"}
        self.assertEqual(set(a.keys()), allowed)
        self.assertEqual(a["severity"], 100)


class TestReport(unittest.TestCase):
    def _config(self):
        return validate_config({"region": "cn-north-4", "project_id": "pid",
                                 "mrs_cluster_ids": ["c1"], "start_ms": 1000, "end_ms": 2000})

    def test_dedup_keeps_higher_severity(self):
        cfg = self._config()
        a1 = anomaly("MRS", "c1", "job", "r1", "FAILED", 1000, 2000, "D-04")
        a2 = anomaly("MRS", "c1", "job", "r1", "KILLED", 1000, 2000, "D-04")
        rep = build_report(cfg, [a1, a2], [], ["mrs:c1"], [])
        self.assertEqual(rep["summary"]["total_anomalies"], 1)
        self.assertEqual(rep["anomalies"][0]["status"], "FAILED")

    def test_coverage_complete_when_no_incomplete(self):
        cfg = self._config()
        rep = build_report(cfg, [], [], ["mrs:c1"], [])
        self.assertTrue(rep["coverage"]["complete"])

    def test_coverage_incomplete_with_source(self):
        cfg = self._config()
        rep = build_report(cfg, [], [], ["mrs:c1"], ["mrs:c1"])
        self.assertFalse(rep["coverage"]["complete"])
        self.assertIn("mrs:c1", rep["coverage"]["incomplete_sources"])

    def test_truncated_when_over_max_records(self):
        cfg = self._config()
        cfg.max_records = 1
        a = anomaly("MRS", "c1", "job", "r1", "FAILED", 1000, 2000, "D-04")
        b = anomaly("MRS", "c1", "job", "r2", "FAILED", 1000, 2000, "D-04")
        rep = build_report(cfg, [a, b], [], ["mrs:c1"], [])
        self.assertFalse(rep["coverage"]["complete"])
        self.assertIn("truncated", rep["coverage"]["incomplete_sources"])

    def test_plan_document_no_cloud(self):
        cfg = self._config()
        plan = plan_document(cfg, ["mrs:c1"])
        self.assertEqual(plan["mode"], "plan")


class TestFields(unittest.TestCase):
    def test_value_first_nonempty(self):
        self.assertEqual(value({"a": None, "b": "x"}, "a", "b"), "x")

    def test_value_default(self):
        self.assertIsNone(value({}, "a"))
        self.assertEqual(value({}, "a", default="d"), "d")


def _dataarts_config(job_names=("job-a",), window_ms=3600_000):
    return validate_config({
        "region": "cn-north-4", "project_id": "pid",
        "workspace_id": "ws-1",
        "dataarts_job_names": list(job_names),
        "start_ms": 1000, "end_ms": 1000 + window_ms,
        "executor": "koocli",
    })


class TestB1TaskOverview(unittest.TestCase):
    @patch("api.dataarts.task_overview.run_koocli")
    def test_overview_extracted(self, mock_run):
        mock_run.return_value = {"task_statistics_overview": [
            {"task_name": "job-a", "fail": 3, "success": 10, "running": 2},
        ]}
        cfg = _dataarts_config()
        execution = []
        overview, meta = task_overview.call(cfg, "koocli", Credentials("a", "s"), execution)
        self.assertEqual(overview["fail"], 3)
        self.assertEqual(overview["success"], 10)
        self.assertTrue(meta.ok)
        self.assertEqual(len(execution), 1)

    @patch("api.dataarts.task_overview.run_koocli")
    def test_overview_empty_on_failure(self, mock_run):
        mock_run.side_effect = RuntimeError("boom")
        cfg = _dataarts_config()
        overview, meta = task_overview.call(cfg, "koocli", Credentials("a", "s"), [])
        self.assertEqual(overview, {})
        self.assertTrue(meta.incomplete)

    @patch("api.dataarts.task_overview.run_koocli")
    def test_query_days_today_for_short_window(self, mock_run):
        mock_run.return_value = {"task_statistics_overview": []}
        cfg = _dataarts_config(window_ms=3600_000)
        task_overview.call(cfg, "koocli", Credentials("a", "s"), [])
        args = mock_run.call_args[0][0]
        self.assertIn("--query_days=today", args)

    @patch("api.dataarts.task_overview.run_koocli")
    def test_query_days_all_for_long_window(self, mock_run):
        mock_run.return_value = {"task_statistics_overview": []}
        cfg = _dataarts_config(window_ms=3 * 86400_000)
        task_overview.call(cfg, "koocli", Credentials("a", "s"), [])
        args = mock_run.call_args[0][0]
        self.assertIn("--query_days=all", args)

    @patch("api.dataarts.task_overview.run_koocli")
    def test_is_own_param_passed(self, mock_run):
        mock_run.return_value = {"task_statistics_overview": []}
        cfg = _dataarts_config()
        task_overview.call(cfg, "koocli", Credentials("a", "s"), [])
        args = mock_run.call_args[0][0]
        self.assertIn("--is_own=false", args)


class TestB3JobInstances(unittest.TestCase):
    @patch("api.dataarts.job_instances.run_koocli")
    def test_instances_returned(self, mock_run):
        mock_run.return_value = {
            "instances": [{"instance_id": "i1", "start_time": 1000, "end_time": 2000}],
            "total": 1,
        }
        cfg = _dataarts_config()
        instances, meta, truncated = job_instances.call(
            cfg, "koocli", Credentials("a", "s"), [], job_name="job-a", status="fail",
        )
        self.assertEqual(len(instances), 1)
        self.assertTrue(meta.ok)
        self.assertFalse(truncated)

    @patch("api.dataarts.job_instances.run_koocli")
    def test_truncated_when_total_exceeds(self, mock_run):
        mock_run.return_value = {"instances": [{"instance_id": "i1"}], "total": 50}
        cfg = _dataarts_config()
        instances, meta, truncated = job_instances.call(
            cfg, "koocli", Credentials("a", "s"), [], job_name="job-a", status="fail",
        )
        self.assertTrue(truncated)

    @patch("api.dataarts.job_instances.run_koocli")
    def test_empty_on_failure(self, mock_run):
        mock_run.side_effect = RuntimeError("boom")
        cfg = _dataarts_config()
        instances, meta, truncated = job_instances.call(
            cfg, "koocli", Credentials("a", "s"), [], job_name="job-a", status="fail",
        )
        self.assertEqual(instances, [])
        self.assertTrue(meta.incomplete)

    @patch("api.dataarts.job_instances.run_koocli")
    def test_status_and_time_params_passed(self, mock_run):
        mock_run.return_value = {"instances": [], "total": 0}
        cfg = _dataarts_config()
        job_instances.call(cfg, "koocli", Credentials("a", "s"), [],
                           job_name="job-a", status="fail",
                           min_plan_time=1000, max_plan_time=2000)
        args = mock_run.call_args[0][0]
        self.assertIn("--status=fail", args)
        self.assertIn("--min_plan_time=1000", args)
        self.assertIn("--max_plan_time=2000", args)
        self.assertIn("--job_name=job-a", args)


class TestB2ListJobs(unittest.TestCase):
    """B2 ListFactoryJobs REST 签名 — spec §13.8 测试要点。"""

    def _make_config(self):
        from common.config import Config
        return Config(
            region="cn-east-3",
            project_id="05e33617900026082f65c0190852ceef",
            workspace_id="4e6044a9f5fd420aaf2d5ea92b705168",
            start_ms=1785081600000,
            end_ms=1785168000000,
        )

    def _make_creds(self):
        from common.credentials import Credentials
        return Credentials(ak="TESTAK1234", sk="TESTSK5678", source="env")

    @mock.patch("api.dataarts.list_jobs.requests")
    def test_b2_filters_last_instance_status_fail(self, mock_req):
        from api.dataarts import list_jobs as B2
        mock_resp = mock.Mock(status_code=200)
        mock_resp.json.return_value = {
            "total": 3,
            "jobs": [
                {"name": "job-fail-1", "status": "SCHEDULING", "last_instance_status": "fail"},
                {"name": "job-ok-1", "status": "SCHEDULING", "last_instance_status": "success"},
                {"name": "job-fail-2", "status": "SCHEDULING", "last_instance_status": "fail"},
            ],
        }
        mock_req.request.return_value = mock_resp
        config = self._make_config()
        creds = self._make_creds()
        execution = []
        names, meta, truncated = B2.call(config, "api", creds, execution,
                                          available_channels={"api"})
        self.assertEqual(sorted(names), ["job-fail-1", "job-fail-2"])
        self.assertFalse(truncated)

    @mock.patch("api.dataarts.list_jobs.requests")
    def test_b2_pagination_offset_step_one(self, mock_req):
        from api.dataarts import list_jobs as B2
        page0 = mock.Mock(status_code=200)
        page0.json.return_value = {"total": 2, "jobs": [{"name": "a", "last_instance_status": "fail"}]}
        page1 = mock.Mock(status_code=200)
        page1.json.return_value = {"total": 2, "jobs": [{"name": "b", "last_instance_status": "fail"}]}
        mock_req.request.side_effect = [page0, page1]
        config = self._make_config()
        creds = self._make_creds()
        execution = []
        names, meta, truncated = B2.call(config, "api", creds, execution,
                                          available_channels={"api"})
        self.assertEqual(sorted(names), ["a", "b"])
        self.assertEqual(mock_req.request.call_count, 2)

    @mock.patch("api.dataarts.list_jobs.requests")
    def test_b2_missing_last_instance_status_skipped(self, mock_req):
        from api.dataarts import list_jobs as B2
        mock_resp = mock.Mock(status_code=200)
        mock_resp.json.return_value = {
            "total": 2,
            "jobs": [
                {"name": "job-no-status", "status": "SCHEDULING"},
                {"name": "job-fail", "status": "SCHEDULING", "last_instance_status": "fail"},
            ],
        }
        mock_req.request.return_value = mock_resp
        config = self._make_config()
        creds = self._make_creds()
        execution = []
        names, meta, truncated = B2.call(config, "api", creds, execution,
                                          available_channels={"api"})
        self.assertEqual(names, ["job-fail"])

    @mock.patch("api.dataarts.list_jobs.requests")
    def test_b2_truncated_on_incomplete(self, mock_req):
        from api.dataarts import list_jobs as B2
        mock_resp = mock.Mock(status_code=500)
        mock_resp.text = "Internal Server Error"
        mock_req.request.return_value = mock_resp
        config = self._make_config()
        creds = self._make_creds()
        execution = []
        names, meta, truncated = B2.call(config, "api", creds, execution,
                                          available_channels={"api"})
        self.assertTrue(meta.incomplete)
        self.assertEqual(names, [])

    @mock.patch("api.dataarts.list_jobs.requests")
    def test_b2_signer_headers_set(self, mock_req):
        from api.dataarts import list_jobs as B2
        mock_resp = mock.Mock(status_code=200)
        mock_resp.json.return_value = {"total": 0, "jobs": []}
        mock_req.request.return_value = mock_resp
        config = self._make_config()
        creds = self._make_creds()
        execution = []
        B2.call(config, "api", creds, execution, available_channels={"api"})
        call_kwargs = mock_req.request.call_args
        headers = call_kwargs.kwargs.get("headers") or {}
        self.assertIn("Authorization", headers)
        self.assertIn("X-Sdk-Date", headers)
        self.assertIn("workspace", headers)

    @mock.patch("api.dataarts.list_jobs.requests")
    def test_b2_empty_total_returns_empty(self, mock_req):
        from api.dataarts import list_jobs as B2
        mock_resp = mock.Mock(status_code=200)
        mock_resp.json.return_value = {"total": 0, "jobs": []}
        mock_req.request.return_value = mock_resp
        config = self._make_config()
        creds = self._make_creds()
        execution = []
        names, meta, truncated = B2.call(config, "api", creds, execution,
                                          available_channels={"api"})
        self.assertEqual(names, [])
        self.assertFalse(truncated)


class TestC1DataArtsInspect(unittest.TestCase):
    @patch("api.dataarts.job_instances.run_koocli")
    @patch("api.dataarts.task_overview.run_koocli")
    def test_full_loop_with_user_job_names(self, mock_b1, mock_b3):
        mock_b1.return_value = {"task_statistics_overview": [{"task_name": "job-a", "fail": 2, "success": 5}]}
        mock_b3.return_value = {
            "instances": [
                {"instance_id": "i1", "start_time": 1000, "end_time": 2000},
                {"instance_id": "i2", "start_time": 1500, "end_time": 2500},
            ],
            "total": 2,
        }
        cfg = _dataarts_config(job_names=("job-a",))
        result = inspect_dataarts(cfg, "koocli", Credentials("a", "s"), [])
        self.assertEqual(len(result["anomalies"]), 2)
        self.assertEqual(result["anomalies"][0]["service"], "DataArtsStudio")
        self.assertEqual(result["anomalies"][0]["diagnosis_route"], "D-01")
        self.assertEqual(result["anomalies"][0]["status"], "fail")
        self.assertEqual(result["overview"]["fail"], 2)
        self.assertEqual(result["incomplete_sources"], [])

    @patch("api.dataarts.job_instances.run_koocli")
    @patch("api.dataarts.task_overview.run_koocli")
    def test_no_failures_no_b3_call(self, mock_b1, mock_b3):
        mock_b1.return_value = {"task_statistics_overview": [{"fail": 0, "success": 5}]}
        cfg = _dataarts_config(job_names=("job-a",))
        result = inspect_dataarts(cfg, "koocli", Credentials("a", "s"), [])
        self.assertEqual(result["anomalies"], [])
        self.assertEqual(result["incomplete_sources"], [])
        mock_b3.assert_not_called()

    @patch("api.dataarts.job_instances.run_koocli")
    @patch("api.dataarts.task_overview.run_koocli")
    def test_user_job_names_drive_b3(self, mock_b1, mock_b3):
        mock_b1.return_value = {"task_statistics_overview": [{"fail": 1}]}
        mock_b3.return_value = {"instances": [], "total": 0}
        cfg = _dataarts_config(job_names=("my-job",))
        inspect_dataarts(cfg, "koocli", Credentials("a", "s"), [])
        b3_args = mock_b3.call_args_list[0][0][0]
        self.assertIn("--job_name=my-job", b3_args)

    @patch("api.dataarts.task_overview.run_koocli")
    def test_no_job_names_fail_zero_complete(self, mock_b1):
        mock_b1.return_value = {"task_statistics_overview": [{"fail": 0, "success": 5}]}
        cfg = _dataarts_config(job_names=())
        result = inspect_dataarts(cfg, "koocli", Credentials("a", "s"), [])
        self.assertEqual(result["anomalies"], [])
        self.assertEqual(result["incomplete_sources"], [])
        self.assertEqual(result["overview"]["success"], 5)

    @patch("api.dataarts.task_overview.run_koocli")
    def test_no_job_names_fail_positive_marks_incomplete(self, mock_b1):
        mock_b1.return_value = {"task_statistics_overview": [{"fail": 3}]}
        cfg = _dataarts_config(job_names=())
        result = inspect_dataarts(cfg, "koocli", Credentials("a", "s"), [])
        self.assertEqual(result["anomalies"], [])
        self.assertIn("dataarts:ws-1:fail_without_job_names", result["incomplete_sources"])
        self.assertEqual(result["overview"]["fail"], 3)

    @patch("api.dataarts.job_instances.run_koocli")
    @patch("api.dataarts.task_overview.run_koocli")
    def test_b3_failure_marks_incomplete(self, mock_b1, mock_b3):
        mock_b1.return_value = {"task_statistics_overview": [{"fail": 1}]}
        mock_b3.side_effect = RuntimeError("boom")
        cfg = _dataarts_config(job_names=("job-a",))
        result = inspect_dataarts(cfg, "koocli", Credentials("a", "s"), [])
        self.assertEqual(result["anomalies"], [])
        self.assertTrue(any("instances_failed" in s for s in result["incomplete_sources"]))

    @patch("api.dataarts.job_instances.run_koocli")
    @patch("api.dataarts.task_overview.run_koocli")
    def test_anomaly_allowlist_only(self, mock_b1, mock_b3):
        mock_b1.return_value = {"task_statistics_overview": [{"fail": 1}]}
        mock_b3.return_value = {"instances": [{"instance_id": "i1", "start_time": 1000, "end_time": 2000}], "total": 1}
        cfg = _dataarts_config(job_names=("job-a",))
        result = inspect_dataarts(cfg, "koocli", Credentials("a", "s"), [])
        allowed = {"service","resource_scope","job_name","record_id","status",
                   "severity","start_time_ms","start_time_asia_shanghai",
                   "end_time_ms","end_time_asia_shanghai","duration_ms","diagnosis_route"}
        self.assertEqual(set(result["anomalies"][0].keys()), allowed)

    @mock.patch("inspectors.dataarts.B1.call")
    @mock.patch("inspectors.dataarts.B3.call")
    def test_record_id_not_plan_time_fallback(self, mock_b3, mock_b1):
        from inspectors.dataarts import inspect
        from common.config import Config
        mock_b1.return_value = ({"fail": 1, "success": 0}, mock.Mock(incomplete=False))
        mock_b3.return_value = (
            [{"plan_time": 1785081600000, "start_time": 1785081600000, "end_time": 1785081700000}],
            mock.Mock(incomplete=False),
            False,
        )
        config = Config(
            region="cn-east-3", project_id="p", workspace_id="ws",
            dataarts_job_names=["job-a"], start_ms=1785081600000, end_ms=1785168000000,
        )
        result = inspect(config, "koocli", mock.Mock(), [],
                         available_channels={"koocli"})
        anomalies = result["anomalies"]
        self.assertEqual(len(anomalies), 1)
        self.assertEqual(anomalies[0]["record_id"], "")

    @mock.patch("inspectors.dataarts.B1.call")
    @mock.patch("inspectors.dataarts.B2.call")
    @mock.patch("inspectors.dataarts.B3.call")
    def test_no_job_names_fail_positive_triggers_b2(self, mock_b3, mock_b2, mock_b1):
        from inspectors.dataarts import inspect
        from common.config import Config
        from common.credentials import Credentials
        mock_b1.return_value = ({"fail": 5, "success": 10}, mock.Mock(incomplete=False))
        mock_b2.return_value = (["job-x", "job-y"], mock.Mock(incomplete=False), False)
        mock_b3.return_value = ([], mock.Mock(incomplete=False), False)
        creds = Credentials(ak="AK", sk="SK", source="env")
        config = Config(
            region="cn-east-3", project_id="p", workspace_id="ws",
            start_ms=1785081600000, end_ms=1785168000000,
        )
        with mock.patch.dict(os.environ, {"I01_YES": "1"}):
            result = inspect(config, "auto", creds, [],
                             available_channels={"koocli", "sdk", "api"},
                             cred_source="env")
        self.assertTrue(mock_b2.called)
        self.assertEqual(result["incomplete_sources"], [])

    @mock.patch("inspectors.dataarts.B1.call")
    @mock.patch("inspectors.dataarts.B2.call")
    def test_b2_returns_empty_marks_incomplete(self, mock_b2, mock_b1):
        from inspectors.dataarts import inspect
        from common.config import Config
        from common.credentials import Credentials
        mock_b1.return_value = ({"fail": 5, "success": 10}, mock.Mock(incomplete=False))
        mock_b2.return_value = ([], mock.Mock(incomplete=False), False)
        creds = Credentials(ak="AK", sk="SK", source="env")
        config = Config(
            region="cn-east-3", project_id="p", workspace_id="ws",
            start_ms=1785081600000, end_ms=1785168000000,
        )
        result = inspect(config, "auto", creds, [],
                         available_channels={"koocli", "sdk", "api"},
                         cred_source="env")
        self.assertIn("dataarts:ws:fail_without_job_names", result["incomplete_sources"])

    @mock.patch("inspectors.dataarts.B1.call")
    @mock.patch("inspectors.dataarts.B2.call")
    def test_b2_incomplete_emits_jobs_discovery_failed(self, mock_b2, mock_b1):
        from inspectors.dataarts import inspect
        from common.config import Config
        from common.credentials import Credentials
        mock_b1.return_value = ({"fail": 5, "success": 10}, mock.Mock(incomplete=False))
        mock_b2.return_value = ([], mock.Mock(incomplete=True), False)
        creds = Credentials(ak="AK", sk="SK", source="env")
        config = Config(
            region="cn-east-3", project_id="p", workspace_id="ws",
            start_ms=1785081600000, end_ms=1785168000000,
        )
        result = inspect(config, "auto", creds, [],
                         available_channels={"koocli", "sdk", "api"},
                         cred_source="env")
        self.assertIn("dataarts:ws:jobs_discovery_failed", result["incomplete_sources"])
        self.assertNotIn("dataarts:ws:fail_without_job_names", result["incomplete_sources"])

    @mock.patch("inspectors.dataarts.B1.call")
    @mock.patch("inspectors.dataarts.B2.call")
    @mock.patch("inspectors.dataarts.B3.call")
    def test_b2_truncated_emits_jobs_discovery_truncated(self, mock_b3, mock_b2, mock_b1):
        from inspectors.dataarts import inspect
        from common.config import Config
        from common.credentials import Credentials
        mock_b1.return_value = ({"fail": 5, "success": 10}, mock.Mock(incomplete=False))
        mock_b2.return_value = (["job-a"], mock.Mock(incomplete=False), True)
        mock_b3.return_value = ([], mock.Mock(incomplete=False), False)
        creds = Credentials(ak="AK", sk="SK", source="env")
        config = Config(
            region="cn-east-3", project_id="p", workspace_id="ws",
            start_ms=1785081600000, end_ms=1785168000000,
        )
        with mock.patch.dict(os.environ, {"I01_YES": "1"}):
            result = inspect(config, "auto", creds, [],
                             available_channels={"koocli", "sdk", "api"},
                             cred_source="env")
        self.assertIn("dataarts:ws:jobs_discovery_truncated", result["incomplete_sources"])

    @mock.patch("inspectors.dataarts.B1.call")
    @mock.patch("inspectors.dataarts.B2.call")
    def test_b2_skipped_when_profile_only(self, mock_b2, mock_b1):
        from inspectors.dataarts import inspect
        from common.config import Config
        mock_b1.return_value = ({"fail": 5, "success": 10}, mock.Mock(incomplete=False))
        config = Config(
            region="cn-east-3", project_id="p", workspace_id="ws",
            start_ms=1785081600000, end_ms=1785168000000,
        )
        result = inspect(config, "auto", None, [],
                         available_channels={"koocli"},
                         cred_source="profile:mb")
        self.assertFalse(mock_b2.called)
        self.assertIn("dataarts:ws:fail_without_job_names", result["incomplete_sources"])


class TestInspectionCLI(unittest.TestCase):
    def _write_config(self, directory: str) -> Path:
        path = Path(directory) / "input.json"
        path.write_text(json.dumps({
            "region": "cn-east-3",
            "project_id": "p",
            "workspace_id": "w",
            "start_ms": 1000,
            "end_ms": 2000,
        }), encoding="utf-8")
        return path

    @patch("inspect_failed_jobs.resolve_credentials")
    @patch("inspect_failed_jobs.configure_cli_language")
    def test_plan_skips_language_configuration_and_credentials(
        self, configure_language, resolve
    ):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            code = inspection_main(["--config", str(path), "--plan"])

        self.assertEqual(code, 0)
        configure_language.assert_not_called()
        resolve.assert_not_called()

    @patch(
        "inspect_failed_jobs.resolve_credentials",
        return_value=(None, "missing", set()),
    )
    @patch("inspect_failed_jobs.configure_cli_language")
    def test_non_plan_sets_language_before_credential_result(
        self, configure_language, resolve
    ):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            code = inspection_main(["--config", str(path)])

        self.assertEqual(code, 2)
        configure_language.assert_called_once_with()
        resolve.assert_called_once_with(profile=None)

    @patch("inspect_failed_jobs.resolve_credentials")
    @patch(
        "inspect_failed_jobs.configure_cli_language",
        side_effect=RuntimeError("configuration failed"),
    )
    def test_language_configuration_failure_exits_before_credentials(
        self, _configure_language, resolve
    ):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            code = inspection_main(["--config", str(path)])

        self.assertEqual(code, 2)
        resolve.assert_not_called()


if __name__ == "__main__":
    unittest.main()
