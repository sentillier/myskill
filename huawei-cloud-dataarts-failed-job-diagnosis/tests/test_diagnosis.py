"""Offline D-01 regression tests; no cloud calls."""
from __future__ import annotations

import json
import io
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from api.dataarts import input_output_tables
from api.obs import cat_object
from api.obs.cat_object import parse_obs_uri
from common.config import Config, validate_config
from common.credentials import Credentials, load_credentials, redact, resolve_credentials
from common.execution import Execution
from common.koocli import run_koocli
from common.obs_config import (
    ObsConfigError,
    _find_endpoint_line,
    _profile_region,
    ensure_obs_configuration,
    interactive_config_command,
    remediation_command,
)
from diagnose_failed_job import ObsReadBlocked, diagnose, main
from diagnosis import (
    classify_root_cause,
    engine_boundary,
    failed_nodes,
    log_excerpt,
    normalize_tables,
    recommended_actions,
)
from report import TOP_LEVEL_KEYS


def config(job_id: str = "5625") -> Config:
    return Config(
        region="cn-north-4",
        project_id="project",
        workspace_id="workspace",
        job_name="job-a",
        instance_id="34765",
        job_id=job_id,
    )


INSTANCE = {
    "jobName": "job-a",
    "instanceId": 34765,
    "status": "fail",
    "nodes": [
        {
            "nodeName": "sql-node-1",
            "status": "fail",
            "type": "DLISQL",
            "queue": "default",
            "logPath": "obs://logs/job-a/error.log",
        }
    ],
}
TABLES = [
    {"data_base": "db", "table_name": "source", "io_type": 0},
    {"data_base": "db", "table_name": "target", "io_type": 1},
]


class TestConfig(unittest.TestCase):
    def test_valid_minimum(self):
        result = validate_config({
            "region": "r", "project_id": "p", "workspace_id": "w",
            "job_name": "j", "instance_id": "i",
        })
        self.assertEqual(result.job_name, "j")
        self.assertEqual(result.job_id, "")

    def test_required_fields(self):
        with self.assertRaisesRegex(ValueError, "workspace_id"):
            validate_config({
                "region": "r", "project_id": "p", "job_name": "j", "instance_id": "i",
            })

    def test_credentials_rejected_from_config(self):
        with self.assertRaisesRegex(ValueError, "credentials"):
            validate_config({
                "region": "r", "project_id": "p", "workspace_id": "w",
                "job_name": "j", "instance_id": "i", "token": "secret",
            })


class TestCredentials(unittest.TestCase):
    def test_supported_spec_env_pair(self):
        creds = load_credentials({
            "HUAWEI_CLOUD_ACCESS_KEY_ID": "ak",
            "HUAWEI_CLOUD_SECRET_ACCESS_KEY": "sk",
        })
        self.assertEqual(creds, Credentials("ak", "sk"))

    @patch("common.credentials.profile_exists", return_value=True)
    def test_profile_only_channel(self, _profile):
        creds, source, channels = resolve_credentials("demo", env={})
        self.assertIsNone(creds)
        self.assertEqual(source, "profile:demo")
        self.assertEqual(channels, {"koocli"})

    @patch("common.credentials.profile_exists", return_value=True)
    def test_explicit_profile_wins_over_environment(self, _profile):
        creds, source, channels = resolve_credentials(
            "demo",
            env={
                "HUAWEI_CLOUD_ACCESS_KEY_ID": "env-ak",
                "HUAWEI_CLOUD_SECRET_ACCESS_KEY": "env-sk",
            },
        )
        self.assertIsNone(creds)
        self.assertEqual(source, "profile:demo")
        self.assertEqual(channels, {"koocli"})

    @patch("common.credentials.profile_exists", return_value=False)
    def test_missing_explicit_profile_does_not_fall_back_to_environment(self, _profile):
        creds, source, channels = resolve_credentials(
            "missing",
            env={
                "HUAWEI_CLOUD_ACCESS_KEY_ID": "env-ak",
                "HUAWEI_CLOUD_SECRET_ACCESS_KEY": "env-sk",
            },
        )
        self.assertIsNone(creds)
        self.assertEqual(source, "profile:missing")
        self.assertEqual(channels, set())

    def test_redacts_values_and_assignments(self):
        creds = Credentials("ACCESS1234", "SECRET1234", "TOKEN1234")
        output = redact("ak=ACCESS1234 sk=SECRET1234 token=TOKEN1234", creds)
        self.assertNotIn("1234", output)
        self.assertIn("****", output)


class TestKooCLI(unittest.TestCase):
    @patch("common.koocli.subprocess.run")
    def test_configure_language_sets_cn_without_readback(self, mocked):
        from common.koocli import configure_cli_language
        mocked.return_value = subprocess.CompletedProcess(
            args=[], returncode=0, stdout="", stderr=""
        )

        configure_cli_language()

        self.assertEqual(
            mocked.call_args.args[0],
            ["hcloud", "configure", "set", "--cli-lang=cn"],
        )
        self.assertNotIn("show", mocked.call_args.args[0])

    @patch("common.koocli.subprocess.run")
    def test_configure_language_failure_is_fatal(self, mocked):
        from common.koocli import configure_cli_language
        mocked.return_value = subprocess.CompletedProcess(
            args=[], returncode=1, stdout="", stderr="configuration failed"
        )

        with self.assertRaisesRegex(RuntimeError, "configuration failed"):
            configure_cli_language()

    @patch("common.koocli.subprocess.run")
    def test_profile_and_workspace_are_passed(self, mocked):
        mocked.return_value = subprocess.CompletedProcess(
            args=[], returncode=0, stdout='{"status":"fail"}', stderr=""
        )
        payload, execution = run_koocli(
            "DGC", "ShowJobInstance",
            ["--workspace=w", "--job_name=j", "--instance_id=i"],
            region="cn-north-4", credentials=None, profile="demo",
        )
        self.assertTrue(execution.ok)
        self.assertEqual(payload["status"], "fail")
        command = mocked.call_args.args[0]
        self.assertIn("--cli-profile=demo", command)
        self.assertIn("--workspace=w", command)

    def test_write_operation_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "rejected"):
            run_koocli(
                "DGC", "StopJobInstance", [], region="r",
                credentials=None, profile=None,
            )


class TestObsConfiguration(unittest.TestCase):
    def _write(self, directory: str, text: str) -> Path:
        path = Path(directory) / ".obsutilconfig"
        path.write_text(text, encoding="utf-8")
        return path

    def test_env_credentials_accept_encrypted_obs_credentials(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write(
                directory,
                "ak=ENC(ciphertext-not-comparable)\n"
                "sk=ENC(other-ciphertext)\n"
                "endpoint=https://OBS.CN-NORTH-4.MYHUAWEICLOUD.COM/\n",
            )
            identity = ensure_obs_configuration(
                "cn-north-4",
                Credentials("active-ak", "active-sk"),
                None,
                path=path,
            )
        self.assertEqual(identity, Credentials("active-ak", "active-sk"))

    @patch("common.obs_config._profile_region", return_value="cn-east-3")
    def test_profile_region_matches_obs_endpoint(self, _profile_region_mock):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write(
                directory,
                "ak=encrypted-value\n"
                "endpoint=obs.cn-east-3.myhuaweicloud.com\n",
            )
            identity = ensure_obs_configuration(
                "cn-east-3", None, "demo", path=path
            )
        self.assertIsNone(identity)

    @patch("common.obs_config.subprocess.run")
    def test_profile_show_reads_only_region(self, mocked):
        mocked.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout=json.dumps({
                "access-key": "HPU****1JM",
                "secret-key": "****",
                "region": "cn-east-3",
            }),
            stderr="",
        )
        self.assertEqual(_profile_region("demo"), "cn-east-3")

    @patch("common.obs_config.subprocess.run")
    def test_profile_show_does_not_require_ak_or_sk(self, mocked):
        mocked.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout=json.dumps({"region": "cn-east-3"}),
            stderr="",
        )
        self.assertEqual(_profile_region("demo"), "cn-east-3")

    @patch("common.obs_config.subprocess.run")
    def test_profile_show_requires_region(self, mocked):
        mocked.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout=json.dumps({"access-key": "HPU****1JM"}),
            stderr="",
        )
        with self.assertRaisesRegex(ObsConfigError, "profile region"):
            _profile_region("demo")

    @patch(
        "common.obs_config._profile_region",
        return_value="cn-north-4",
    )
    def test_profile_region_mismatch_is_rejected(self, _profile_region_mock):
        with self.assertRaisesRegex(ObsConfigError, "region"):
            ensure_obs_configuration(
                "cn-east-3", None, "demo", path=Path("/not/read")
            )

    def test_region_mismatch_does_not_leak_credentials(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write(
                directory,
                "ak=unreadable-encrypted-value\n"
                "endpoint=obs.cn-east-3.myhuaweicloud.com\n",
            )
            with self.assertRaises(ObsConfigError) as raised:
                ensure_obs_configuration(
                    "cn-north-4",
                    Credentials("active-ak", "active-sk"),
                    None,
                    path=path,
                )
        message = str(raised.exception)
        self.assertIn("region", message)
        self.assertNotIn("active-ak", message)
        self.assertNotIn("active-sk", message)

    def test_missing_obs_config_fails_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ObsConfigError):
                ensure_obs_configuration(
                    "cn-north-4",
                    Credentials("active-ak", "active-sk"),
                    None,
                    path=Path(directory) / "missing",
                )

    def test_find_endpoint_line_reads_file_without_shell(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / ".obsutilconfig"
            path.write_text(
                "ak=encrypted\n"
                "endpoint=obs.cn-east-3.myhuaweicloud.com\n"
                "sk=also-encrypted\n",
                encoding="utf-8",
            )
            result = _find_endpoint_line(path)
        self.assertEqual(result, "endpoint=obs.cn-east-3.myhuaweicloud.com")

    def test_find_endpoint_line_returns_empty_when_missing(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / ".obsutilconfig"
            path.write_text("ak=encrypted\nsk=also-encrypted\n", encoding="utf-8")
            self.assertEqual(_find_endpoint_line(path), "")

    def test_obs_ak_value_is_not_read_or_compared(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write(
                directory,
                "ak=this-may-be-any-encrypted-ciphertext\n"
                "sk=also-encrypted\n"
                "endpoint=obs.cn-north-4.myhuaweicloud.com\n",
            )
            result = ensure_obs_configuration(
                "cn-north-4",
                Credentials("completely-different-ak", "active-sk"),
                None,
                path=path,
            )
        self.assertEqual(
            result,
            Credentials("completely-different-ak", "active-sk"),
        )

    def test_configuration_commands(self):
        self.assertEqual(
            remediation_command("cn-east-3"),
            "hcloud OBS config -i=你的AK -k=你的SK "
            "-e=obs.cn-east-3.myhuaweicloud.com",
        )
        self.assertEqual(
            interactive_config_command(),
            "hcloud obs config -interactive",
        )


class TestDiagnosisLogic(unittest.TestCase):
    def test_failed_node_filter(self):
        self.assertEqual(failed_nodes(INSTANCE)[0]["nodeName"], "sql-node-1")

    def test_engine_boundaries(self):
        expected = {
            "DLISQL": "DLI", "DLI Spark": "DLI", "DWS SQL": "DWS",
            "MRSSpark": "MRS", "MapReduce": "MRS", "CDMJob": "CDM",
            "Shell": "DataArtsStudio",
        }
        for node_type, boundary in expected.items():
            self.assertEqual(engine_boundary(node_type), boundary)

    def test_sql_classification_uses_type_and_log(self):
        self.assertEqual(
            classify_root_cause("DLISQL", "ParseException: syntax error near FROM"),
            "sql-error",
        )

    def test_ambiguous_log_is_unknown(self):
        text = "syntax error; dependency failed"
        self.assertEqual(classify_root_cause("Shell", text), "unknown")

    def test_mrs_boundary_classification(self):
        self.assertEqual(
            classify_root_cause("MRSSpark", "Spark executor failed"),
            "mrs-job-failure",
        )

    def test_log_excerpt_is_truncated_and_redacted(self):
        secret = Credentials("ACCESS1234", "SECRET1234")
        text = "\n".join(f"ERROR line {index} SECRET1234" for index in range(50))
        excerpt = log_excerpt(text, secret)
        self.assertNotIn("SECRET1234", excerpt)
        self.assertLessEqual(len(excerpt.splitlines()), 20)

    def test_tables_normalized(self):
        affected, inputs, outputs = normalize_tables(TABLES)
        self.assertEqual(inputs, ["db.source"])
        self.assertEqual(outputs, ["db.target"])
        self.assertEqual(affected[1]["role"], "output")

    def test_recommendations_are_r1_only(self):
        actions = recommended_actions("dependency-failed")
        self.assertTrue(all("action" in item and "eligible" in item for item in actions))

    def test_obs_uri(self):
        self.assertEqual(
            parse_obs_uri("obs://bucket/path/a b.log"),
            ("bucket", "path/a b.log"),
        )
        with self.assertRaises(ValueError):
            parse_obs_uri("https://bucket/path")

    def test_tables_require_job_id_without_cloud_call(self):
        with patch("api.dataarts.input_output_tables.run_koocli") as run:
            tables, truncated, execution = input_output_tables.call(
                config(job_id=""), Credentials("ak", "sk"), None
            )
        run.assert_not_called()
        self.assertEqual(tables, [])
        self.assertFalse(truncated)
        self.assertFalse(execution.ok)

    def test_invalid_log_path_does_not_call_cloud(self):
        with patch("api.obs.cat_object.subprocess.run") as run:
            body, execution = cat_object.call(
                "https://bucket/log", Credentials("ak", "sk")
            )
        run.assert_not_called()
        self.assertEqual(body, "")
        self.assertFalse(execution.ok)

    @patch("api.obs.cat_object.subprocess.run")
    def test_obs_cat_uses_exact_argument_array_without_profile(self, run):
        run.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout="ERROR example",
            stderr="",
        )
        body, execution = cat_object.call(
            "obs://bucket/path/error.log", Credentials("ak", "sk")
        )
        self.assertEqual(body, "ERROR example")
        self.assertTrue(execution.ok)
        self.assertEqual(
            run.call_args.args[0],
            ["hcloud", "OBS", "cat", "obs://bucket/path/error.log"],
        )
        self.assertNotIn("shell", run.call_args.kwargs)

    @patch("api.obs.cat_object.subprocess.run")
    def test_obs_cat_failure_redacts_credentials(self, run):
        run.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=1,
            stdout="",
            stderr="request failed for active-ak and active-sk",
        )
        body, execution = cat_object.call(
            "obs://bucket/path/error.log",
            Credentials("active-ak", "active-sk"),
        )
        self.assertEqual(body, "")
        self.assertFalse(execution.ok)
        self.assertNotIn("active-ak", execution.error)
        self.assertNotIn("active-sk", execution.error)

    @patch("api.obs.cat_object.subprocess.run")
    def test_obs_cat_classifies_failures(self, run):
        cases = {
            "InvalidAccessKeyId": cat_object.AUTHENTICATION,
            "AccessDenied: forbidden": cat_object.ACCESS_DENIED,
            "NoSuchKey": cat_object.OBJECT_NOT_FOUND,
            "PermanentRedirect: wrong endpoint": cat_object.ENDPOINT,
            "could not resolve host": cat_object.NETWORK,
            "unexpected failure": cat_object.OTHER,
        }
        for message, expected in cases.items():
            with self.subTest(message=message):
                run.return_value = subprocess.CompletedProcess(
                    args=[], returncode=1, stdout="", stderr=message
                )
                _body, execution = cat_object.call("obs://bucket/path/log")
                self.assertEqual(execution.error_kind, expected)

    @patch(
        "api.obs.cat_object.subprocess.run",
        side_effect=subprocess.TimeoutExpired(["hcloud"], 60),
    )
    def test_obs_cat_timeout_is_network_error(self, _run):
        _body, execution = cat_object.call("obs://bucket/path/log")
        self.assertFalse(execution.ok)
        self.assertEqual(execution.error_kind, cat_object.NETWORK)

    @patch("api.obs.cat_object.subprocess.run")
    def test_obs_cat_empty_body_is_classified(self, run):
        run.return_value = subprocess.CompletedProcess(
            args=[], returncode=0, stdout=" \n", stderr=""
        )
        _body, execution = cat_object.call("obs://bucket/path/log")
        self.assertFalse(execution.ok)
        self.assertEqual(execution.error_kind, cat_object.EMPTY_BODY)


class TestOrchestration(unittest.TestCase):
    @patch("diagnose_failed_job.B10.call")
    @patch("diagnose_failed_job.B11.call")
    @patch("diagnose_failed_job.B8.call")
    def test_complete_report_exit_semantics(self, b8, b11, b10):
        b8.return_value = (INSTANCE, Execution("DGC.ShowJobInstance", True, 1))
        b11.return_value = (
            "ParseException: syntax error near FROM",
            Execution("hcloud OBS cat", True, 1),
        )
        b10.return_value = (
            TABLES, False,
            Execution("DataArtsStudio.ListJobInputOutputTables", True, 1),
        )
        report, complete = diagnose(config(), Credentials("ak", "sk"), None)
        self.assertTrue(complete)
        self.assertEqual(tuple(report), TOP_LEVEL_KEYS)
        self.assertEqual(report["summary"]["confidence"], "evidence-backed")
        self.assertEqual(report["summary"]["root_cause_category"], "sql-error")
        self.assertEqual(report["service_boundary"], "DLI")
        self.assertEqual(report["write_actions_executed"], [])
        self.assertEqual(len(report["affected_objects"]), 2)
        self.assertTrue(any(
            item["source"] == "hcloud OBS cat" for item in report["evidence"]
        ))
        serialized = json.dumps(report)
        self.assertNotIn("ak", serialized)
        self.assertNotIn("sk", serialized)

    @patch("diagnose_failed_job.B10.call")
    @patch("diagnose_failed_job.B11.call")
    @patch("diagnose_failed_job.B8.call")
    def test_failed_table_evidence_is_partial(self, b8, b11, b10):
        b8.return_value = (INSTANCE, Execution("DGC.ShowJobInstance", True, 1))
        b11.return_value = (
            "syntax error", Execution("hcloud OBS cat", True, 1)
        )
        b10.return_value = (
            [], False,
            Execution("DataArtsStudio.ListJobInputOutputTables", False, 1, "unsupported"),
        )
        report, complete = diagnose(config(), Credentials("ak", "sk"), None)
        self.assertFalse(complete)
        self.assertEqual(report["summary"]["confidence"], "partial")
        self.assertTrue(any("unsupported" in item for item in report["limitations"]))

    @patch("diagnose_failed_job.B10.call")
    @patch("diagnose_failed_job.B8.call")
    def test_no_failed_node_skips_obs(self, b8, b10):
        b8.return_value = (
            {"status": "fail", "nodes": []},
            Execution("DGC.ShowJobInstance", True, 1),
        )
        b10.return_value = (TABLES, False, Execution("tables", True, 1))
        with patch("diagnose_failed_job.B11.call") as b11:
            report, complete = diagnose(config(), Credentials("ak", "sk"), None)
            b11.assert_not_called()
        self.assertFalse(complete)
        self.assertEqual(report["summary"]["failed_node_name"], "")

    @patch("diagnose_failed_job.B10.call")
    @patch("diagnose_failed_job.B11.call")
    @patch("diagnose_failed_job.B8.call")
    def test_obs_object_not_found_is_path_evidence_failure(self, b8, b11, b10):
        b8.return_value = (INSTANCE, Execution("DGC.ShowJobInstance", True, 1))
        b11.return_value = (
            "",
            Execution(
                "hcloud OBS cat",
                False,
                1,
                "NoSuchKey",
                cat_object.OBJECT_NOT_FOUND,
            ),
        )
        b10.return_value = (
            TABLES, False,
            Execution("DataArtsStudio.ListJobInputOutputTables", True, 1),
        )
        report, complete = diagnose(config(), Credentials("ak", "sk"), None)
        self.assertFalse(complete)
        limitation = " ".join(report["limitations"])
        self.assertIn("object not found for logPath", limitation)
        self.assertNotIn("credential", limitation.lower())

    @patch("diagnose_failed_job.B11.call")
    @patch("diagnose_failed_job.B8.call")
    def test_obs_authentication_failure_interrupts_diagnosis(self, b8, b11):
        b8.return_value = (INSTANCE, Execution("DGC.ShowJobInstance", True, 1))
        b11.return_value = (
            "",
            Execution(
                "hcloud OBS cat",
                False,
                1,
                "InvalidAccessKeyId",
                cat_object.AUTHENTICATION,
            ),
        )
        with self.assertRaises(ObsReadBlocked) as raised:
            diagnose(config(), Credentials("ak", "sk"), None)
        self.assertEqual(raised.exception.kind, cat_object.AUTHENTICATION)

    @patch("diagnose_failed_job.B10.call")
    @patch("diagnose_failed_job.B11.call")
    @patch("diagnose_failed_job.B8.call")
    def test_obs_network_failure_reports_network_and_interactive_hint(
        self, b8, b11, b10
    ):
        b8.return_value = (INSTANCE, Execution("DGC.ShowJobInstance", True, 1))
        b11.return_value = (
            "",
            Execution(
                "hcloud OBS cat",
                False,
                1,
                "could not resolve host",
                cat_object.NETWORK,
            ),
        )
        b10.return_value = (
            TABLES, False,
            Execution("DataArtsStudio.ListJobInputOutputTables", True, 1),
        )
        report, complete = diagnose(config(), Credentials("ak", "sk"), None)
        self.assertFalse(complete)
        limitation = " ".join(report["limitations"])
        self.assertIn("network", limitation)
        self.assertIn("hcloud obs config -interactive", limitation)


class TestCLI(unittest.TestCase):
    def setUp(self):
        self.configure_language_patcher = patch(
            "diagnose_failed_job.configure_cli_language"
        )
        self.configure_language = self.configure_language_patcher.start()
        self.addCleanup(self.configure_language_patcher.stop)

    def _write_config(self, directory: str) -> Path:
        path = Path(directory) / "input.json"
        path.write_text(json.dumps({
            "region": "r", "project_id": "p", "workspace_id": "w",
            "job_name": "j", "instance_id": "i",
        }), encoding="utf-8")
        return path

    @patch("diagnose_failed_job.ensure_obs_configuration")
    @patch("diagnose_failed_job.resolve_credentials")
    def test_plan_does_not_check_credentials(self, resolve, ensure_obs):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            output = Path(directory) / "plan.json"
            code = main(["--config", str(path), "--plan", "--output", str(output)])
            document = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(code, 0)
        self.assertEqual(document["cloud_calls_executed"], [])
        self.assertTrue(any(
            "hcloud obs config -interactive" in step
            for step in document["steps"]
        ))
        resolve.assert_not_called()
        ensure_obs.assert_not_called()
        self.configure_language.assert_not_called()

    @patch("diagnose_failed_job.ensure_obs_configuration")
    @patch("diagnose_failed_job.resolve_credentials", return_value=(None, "missing", set()))
    def test_missing_credentials_exit_2(self, _resolve, ensure_obs):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            code = main(["--config", str(path)])
        self.assertEqual(code, 2)
        self.configure_language.assert_called_once_with()
        ensure_obs.assert_not_called()

    def test_invalid_config_exit_2(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            path.write_text("{}", encoding="utf-8")
            code = main(["--config", str(path), "--plan"])
        self.assertEqual(code, 2)

    @patch(
        "diagnose_failed_job.ensure_obs_configuration",
        return_value=Credentials("a", "s"),
    )
    @patch("diagnose_failed_job.resolve_credentials", return_value=(Credentials("a", "s"), "env", {"koocli"}))
    @patch("diagnose_failed_job.diagnose")
    def test_complete_diagnosis_exit_0(self, diagnose_mock, _resolve, ensure_obs):
        diagnose_mock.return_value = ({"complete": True}, True)
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            output = Path(directory) / "report.json"
            code = main(["--config", str(path), "--output", str(output)])
            document = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(code, 0)
        self.assertTrue(document["complete"])
        ensure_obs.assert_called_once()
        self.assertEqual(
            diagnose_mock.call_args.kwargs["redaction_credentials"],
            Credentials("a", "s"),
        )

    @patch("diagnose_failed_job.ensure_obs_configuration", return_value=None)
    @patch(
        "diagnose_failed_job.resolve_credentials",
        return_value=(None, "profile:demo", {"koocli"}),
    )
    @patch("diagnose_failed_job.diagnose")
    def test_masked_profile_diagnosis_can_continue(
        self, diagnose_mock, _resolve, ensure_obs
    ):
        diagnose_mock.return_value = ({"complete": True}, True)
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            code = main(["--config", str(path), "--profile", "demo"])
        self.assertEqual(code, 0)
        ensure_obs.assert_called_once()
        self.assertEqual(diagnose_mock.call_args.args[1:], (None, "demo"))
        self.assertIsNone(
            diagnose_mock.call_args.kwargs["redaction_credentials"]
        )

    @patch(
        "diagnose_failed_job.ensure_obs_configuration",
        return_value=Credentials("a", "s"),
    )
    @patch("diagnose_failed_job.resolve_credentials", return_value=(Credentials("a", "s"), "env", {"koocli"}))
    @patch("diagnose_failed_job.diagnose")
    def test_partial_diagnosis_exit_3(self, diagnose_mock, _resolve, _ensure):
        diagnose_mock.return_value = ({"complete": False}, False)
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            code = main(["--config", str(path)])
        self.assertEqual(code, 3)

    @patch("diagnose_failed_job.diagnose")
    @patch(
        "diagnose_failed_job.ensure_obs_configuration",
        side_effect=ObsConfigError(("region",)),
    )
    @patch(
        "diagnose_failed_job.resolve_credentials",
        return_value=(Credentials("secret-ak", "secret-sk"), "env", {"koocli"}),
    )
    def test_obs_region_mismatch_exit_2_without_cloud_calls(
        self, _resolve, _ensure, diagnose_mock
    ):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            stderr = io.StringIO()
            with patch("sys.stderr", stderr):
                code = main(["--config", str(path)])
        self.assertEqual(code, 2)
        diagnose_mock.assert_not_called()
        message = stderr.getvalue()
        self.assertIn(
            "hcloud OBS config -i=你的AK -k=你的SK "
            "-e=obs.r.myhuaweicloud.com",
            message,
        )
        self.assertIn("hcloud obs config -interactive", message)
        self.assertNotIn("secret-ak", message)
        self.assertNotIn("secret-sk", message)

    @patch(
        "diagnose_failed_job.ensure_obs_configuration",
        return_value=Credentials("a", "s"),
    )
    @patch(
        "diagnose_failed_job.resolve_credentials",
        return_value=(Credentials("a", "s"), "env", {"koocli"}),
    )
    @patch(
        "diagnose_failed_job.diagnose",
        side_effect=ObsReadBlocked(
            cat_object.ACCESS_DENIED,
            "AccessDenied",
        ),
    )
    def test_obs_access_denied_exit_2_with_configuration_hints(
        self, _diagnose, _resolve, _ensure
    ):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            stderr = io.StringIO()
            with patch("sys.stderr", stderr):
                code = main(["--config", str(path)])
        self.assertEqual(code, 2)
        message = stderr.getvalue()
        self.assertIn("authentication or access denied", message)
        self.assertIn(
            "hcloud OBS config -i=你的AK -k=你的SK "
            "-e=obs.r.myhuaweicloud.com",
            message,
        )
        self.assertIn("hcloud obs config -interactive", message)

    @patch(
        "diagnose_failed_job.ensure_obs_configuration",
        return_value=Credentials("a", "s"),
    )
    @patch(
        "diagnose_failed_job.resolve_credentials",
        return_value=(Credentials("a", "s"), "env", {"koocli"}),
    )
    @patch(
        "diagnose_failed_job.diagnose",
        side_effect=ObsReadBlocked(
            cat_object.ENDPOINT,
            "PermanentRedirect",
        ),
    )
    def test_obs_endpoint_error_exit_2_with_region_hint(
        self, _diagnose, _resolve, _ensure
    ):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            stderr = io.StringIO()
            with patch("sys.stderr", stderr):
                code = main(["--config", str(path)])
        self.assertEqual(code, 2)
        message = stderr.getvalue()
        self.assertIn("endpoint/region error", message)
        self.assertIn("hcloud obs config -interactive", message)


if __name__ == "__main__":
    unittest.main()
