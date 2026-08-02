"""Offline D-01 regression tests; no cloud calls."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from api.obs.show_object import parse_obs_uri
from api.dataarts import input_output_tables
from api.obs import show_object
from common.config import Config, validate_config
from common.credentials import Credentials, load_credentials, redact, resolve_credentials
from common.execution import Execution
from common.koocli import run_koocli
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
        with patch("api.obs.show_object.run_koocli") as run:
            body, execution = show_object.call(
                config(), "https://bucket/log", Credentials("ak", "sk"), None
            )
        run.assert_not_called()
        self.assertEqual(body, "")
        self.assertFalse(execution.ok)


class TestOrchestration(unittest.TestCase):
    @patch("diagnose_failed_job.B10.call")
    @patch("diagnose_failed_job.B11.call")
    @patch("diagnose_failed_job.B8.call")
    def test_complete_report_exit_semantics(self, b8, b11, b10):
        b8.return_value = (INSTANCE, Execution("DGC.ShowJobInstance", True, 1))
        b11.return_value = (
            "ParseException: syntax error near FROM",
            Execution("OBS.ShowObject", True, 1),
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
        serialized = json.dumps(report)
        self.assertNotIn("ak", serialized)
        self.assertNotIn("sk", serialized)

    @patch("diagnose_failed_job.B10.call")
    @patch("diagnose_failed_job.B11.call")
    @patch("diagnose_failed_job.B8.call")
    def test_failed_table_evidence_is_partial(self, b8, b11, b10):
        b8.return_value = (INSTANCE, Execution("DGC.ShowJobInstance", True, 1))
        b11.return_value = (
            "syntax error", Execution("OBS.ShowObject", True, 1)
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

    @patch("diagnose_failed_job.resolve_credentials")
    def test_plan_does_not_check_credentials(self, resolve):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            output = Path(directory) / "plan.json"
            code = main(["--config", str(path), "--plan", "--output", str(output)])
            document = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(code, 0)
        self.assertEqual(document["cloud_calls_executed"], [])
        resolve.assert_not_called()

    @patch("diagnose_failed_job.resolve_credentials", return_value=(None, "missing", set()))
    def test_missing_credentials_exit_2(self, _resolve):
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            code = main(["--config", str(path)])
        self.assertEqual(code, 2)

    def test_invalid_config_exit_2(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            path.write_text("{}", encoding="utf-8")
            code = main(["--config", str(path), "--plan"])
        self.assertEqual(code, 2)

    @patch("diagnose_failed_job.resolve_credentials", return_value=(Credentials("a", "s"), "env", {"koocli"}))
    @patch("diagnose_failed_job.diagnose")
    def test_complete_diagnosis_exit_0(self, diagnose_mock, _resolve):
        diagnose_mock.return_value = ({"complete": True}, True)
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            output = Path(directory) / "report.json"
            code = main(["--config", str(path), "--output", str(output)])
            document = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(code, 0)
        self.assertTrue(document["complete"])

    @patch("diagnose_failed_job.resolve_credentials", return_value=(Credentials("a", "s"), "env", {"koocli"}))
    @patch("diagnose_failed_job.diagnose")
    def test_partial_diagnosis_exit_3(self, diagnose_mock, _resolve):
        diagnose_mock.return_value = ({"complete": False}, False)
        with tempfile.TemporaryDirectory() as directory:
            path = self._write_config(directory)
            code = main(["--config", str(path)])
        self.assertEqual(code, 3)


if __name__ == "__main__":
    unittest.main()
