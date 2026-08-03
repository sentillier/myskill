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
    CredentialFingerprint,
    ObsConfigError,
    _grep_line,
    _profile_identity,
    ensure_obs_configuration,
    remediation_command,
)
from diagnose_failed_job import diagnose, main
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

    def test_env_identity_matches_obs_config(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write(
                directory,
                "ak=active-ak\n"
                "endpoint=https://OBS.CN-NORTH-4.MYHUAWEICLOUD.COM/\n",
            )
            identity = ensure_obs_configuration(
                "cn-north-4",
                Credentials("active-ak", "active-sk"),
                None,
                path=path,
            )
        self.assertEqual(identity, Credentials("active-ak", "active-sk"))

    @patch("common.obs_config._profile_identity")
    def test_profile_identity_matches_obs_config(self, profile_identity):
        profile_identity.return_value = (
            CredentialFingerprint("HPU", "1JM"),
            "cn-east-3",
        )
        with tempfile.TemporaryDirectory() as directory:
            path = self._write(
                directory,
                "ak=HPU1234567891JM\n"
                "endpoint=obs.cn-east-3.myhuaweicloud.com\n",
            )
            identity = ensure_obs_configuration(
                "cn-east-3", None, "demo", path=path
            )
        self.assertIsNone(identity)

    @patch("common.obs_config.subprocess.run")
    def test_profile_show_accepts_masked_ak_and_masked_sk(self, mocked):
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
        fingerprint, region = _profile_identity("demo")
        self.assertEqual(fingerprint, CredentialFingerprint("HPU", "1JM"))
        self.assertEqual(region, "cn-east-3")
        serialized = repr((fingerprint, region))
        self.assertNotIn("****", serialized)

    @patch("common.obs_config.subprocess.run")
    def test_profile_show_rejects_unparseable_ak(self, mocked):
        mocked.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout=json.dumps({
                "access-key": "fully-visible-ak",
                "secret-key": "****",
                "region": "cn-east-3",
            }),
            stderr="",
        )
        with self.assertRaisesRegex(ObsConfigError, "AK fingerprint"):
            _profile_identity("demo")

    @patch("common.obs_config.subprocess.run")
    def test_profile_show_requires_configured_sk(self, mocked):
        mocked.return_value = subprocess.CompletedProcess(
            args=[],
            returncode=0,
            stdout=json.dumps({
                "access-key": "HPU****1JM",
                "secret-key": "",
                "region": "cn-east-3",
            }),
            stderr="",
        )
        with self.assertRaisesRegex(ObsConfigError, "profile SK"):
            _profile_identity("demo")

    @patch(
        "common.obs_config._profile_identity",
        return_value=(CredentialFingerprint("HPU", "1JM"), "cn-north-4"),
    )
    def test_profile_region_mismatch_is_rejected(self, _profile_identity_mock):
        with self.assertRaisesRegex(ObsConfigError, "region"):
            ensure_obs_configuration(
                "cn-east-3", None, "demo", path=Path("/not/read")
            )

    def test_region_mismatch_does_not_leak_credentials(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write(
                directory,
                "ak=active-ak\n"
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

    @patch("common.obs_config.subprocess.run")
    def test_grep_uses_argument_array_without_shell(self, run):
        run.return_value = subprocess.CompletedProcess(
            args=[], returncode=0, stdout="ak=HPU1231JM\n", stderr=""
        )
        result = _grep_line(
            Path("/tmp/example-obs-config"),
            "^anchored$",
            "AK fingerprint",
        )
        self.assertEqual(result, "ak=HPU1231JM")
        self.assertEqual(
            run.call_args.args[0],
            [
                "grep",
                "-E",
                "-i",
                "-m",
                "1",
                "^anchored$",
                "/tmp/example-obs-config",
            ],
        )
        self.assertNotIn("shell", run.call_args.kwargs)

    def test_ak_fingerprint_mismatch_fails_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write(
                directory,
                "ak=other-ak\n"
                "endpoint=obs.cn-north-4.myhuaweicloud.com\n",
            )
            with self.assertRaisesRegex(ObsConfigError, "AK fingerprint"):
                ensure_obs_configuration(
                    "cn-north-4",
                    Credentials("active-ak", "active-sk"),
                    None,
                    path=path,
                )

    def test_remediation_command(self):
        self.assertEqual(
            remediation_command("cn-east-3"),
            "hcloud OBS config -i=你的AK -k=你的SK "
            "-e=obs.cn-east-3.myhuaweicloud.com",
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


class TestCLI(unittest.TestCase):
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
        resolve.assert_not_called()
        ensure_obs.assert_not_called()

    @patch("diagnose_failed_job.ensure_obs_configuration")
    @patch("diagnose_failed_job.resolve_credentials", return_value=(None, "missing", set()))
    def test_missing_credentials_exit_2(self, _resolve, ensure_obs):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            code = main(["--config", str(path)])
        self.assertEqual(code, 2)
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
        side_effect=ObsConfigError(("AK fingerprint", "region")),
    )
    @patch(
        "diagnose_failed_job.resolve_credentials",
        return_value=(Credentials("secret-ak", "secret-sk"), "env", {"koocli"}),
    )
    def test_obs_mismatch_exit_2_without_cloud_calls(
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
        self.assertNotIn("secret-ak", message)
        self.assertNotIn("secret-sk", message)


if __name__ == "__main__":
    unittest.main()
