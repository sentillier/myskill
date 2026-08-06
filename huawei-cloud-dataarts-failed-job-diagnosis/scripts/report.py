"""D5 plan document and D6 fixed-contract diagnosis report."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

from common.config import Config
from common.credentials import Credentials, redact

SHANGHAI = timezone(timedelta(hours=8))
TOP_LEVEL_KEYS = (
    "schema_version",
    "scene_id",
    "read_write_level",
    "generated_at_asia_shanghai",
    "scope",
    "summary",
    "affected_objects",
    "evidence",
    "service_boundary",
    "recommended_actions",
    "write_actions_executed",
    "limitations",
)


def plan_document(config: Config) -> dict[str, Any]:
    return {
        "schema_version": "1.0",
        "scene_id": "D-01",
        "mode": "plan",
        "read_write_level": "R0/R1",
        "scope": {
            "region": config.region,
            "project_id": config.project_id,
            "workspace_id": config.workspace_id,
            "job_name": config.job_name,
            "instance_id": config.instance_id,
        },
        "steps": [
            "credential gate (skipped in plan mode)",
            "user confirms OBS AK/SK with hcloud obs config -interactive",
            "OBS configuration and region gate (skipped in plan mode)",
            "DGC.ShowJobInstance (GET)",
            "locate status=fail node",
            "hcloud OBS cat (read-only object stream and capability check)",
            "DataArtsStudio.ListJobInputOutputTables (GET; requires job_id)",
            "classify root cause and engine boundary",
            "assemble read-only evidence and R1 recommendations",
        ],
        "executor": "koocli",
        "cloud_calls_executed": [],
        "note": "plan mode: no cloud calls",
    }


def build_report(
    config: Config,
    *,
    instance: dict[str, Any] | None,
    node: dict[str, Any] | None,
    log_excerpt: str,
    root_cause: str,
    boundary: str,
    affected_objects: list[dict[str, str]],
    input_tables: list[str],
    output_tables: list[str],
    recommendations: list[dict[str, Any]],
    complete: bool,
    instance_evidence: bool,
    log_evidence: bool,
    table_evidence: bool,
    limitations: list[str],
    credentials: Credentials | None,
) -> dict[str, Any]:
    instance = instance or {}
    node = node or {}
    node_name = str(node.get("nodeName") or node.get("node_name") or "")
    node_type = str(node.get("type") or "")
    evidence: list[dict[str, Any]] = []

    if instance_evidence:
        evidence.append({
            "source": "DGC.ShowJobInstance",
            "key": "instance.status",
            "value": redact(instance.get("status", ""), credentials),
        })
    if node:
        evidence.extend([
            {
                "source": "DGC.ShowJobInstance",
                "key": "node.status",
                "value": redact(node.get("status", ""), credentials),
                "node_name": redact(node_name, credentials),
            },
            {
                "source": "DGC.ShowJobInstance",
                "key": "node.type",
                "value": redact(node_type, credentials),
                "node_name": redact(node_name, credentials),
            },
        ])
        log_path = str(node.get("logPath") or node.get("log_path") or "")
        if log_path:
            evidence.append({
                "source": "DGC.ShowJobInstance",
                "key": "node.logPath",
                "value": redact(log_path, credentials),
                "node_name": redact(node_name, credentials),
            })
    if log_evidence:
        evidence.append({
            "source": "hcloud OBS cat",
            "key": "log_excerpt",
            "value": log_excerpt,
            "node_name": redact(node_name, credentials),
        })
    if table_evidence:
        evidence.extend([
            {
                "source": "DataArtsStudio.ListJobInputOutputTables",
                "key": "input_tables",
                "value": [redact(name, credentials) for name in input_tables],
            },
            {
                "source": "DataArtsStudio.ListJobInputOutputTables",
                "key": "output_tables",
                "value": [redact(name, credentials) for name in output_tables],
            },
        ])

    report = {
        "schema_version": "1.0",
        "scene_id": "D-01",
        "read_write_level": "R0/R1",
        "generated_at_asia_shanghai": datetime.now(tz=SHANGHAI).isoformat(),
        "scope": {
            "region": config.region,
            "project_id": redact(config.project_id, credentials),
            "workspace_id": redact(config.workspace_id, credentials),
            "job_name": redact(config.job_name, credentials),
            "instance_id": redact(config.instance_id, credentials),
        },
        "summary": {
            "status": "abnormal",
            "severity": "high",
            "confidence": "evidence-backed" if complete else "partial",
            "root_cause_category": root_cause,
            "failed_node_name": redact(node_name, credentials),
            "failed_node_type": redact(node_type, credentials),
            "engine_boundary": boundary,
        },
        "affected_objects": [
            {
                "type": item["type"],
                "name": redact(item["name"], credentials),
                "role": item["role"],
            }
            for item in affected_objects
        ],
        "evidence": evidence,
        "service_boundary": boundary,
        "recommended_actions": recommendations,
        "write_actions_executed": [],
        "limitations": list(dict.fromkeys(redact(item, credentials, limit=500) for item in limitations)),
    }
    assert tuple(report) == TOP_LEVEL_KEYS
    return report
