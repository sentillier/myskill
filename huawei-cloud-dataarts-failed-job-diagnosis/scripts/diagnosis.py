"""J1-J4 failure diagnosis logic."""
from __future__ import annotations

import re
from typing import Any, Iterable

from common.credentials import Credentials, redact

ENGINE_BOUNDARIES = {
    "DLISQL": "DLI",
    "DLISPARK": "DLI",
    "DWSSQL": "DWS",
    "MRSSPARK": "MRS",
    "MAPREDUCE": "MRS",
    "MRSFLINKJOB": "MRS",
    "MRSHETUENGINE": "MRS",
    "CDMJOB": "CDM",
}

_RULES: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("resource-insufficient", (
        r"out\s*of\s*memory", r"insufficient\s+resource", r"queue.*capacity",
        r"container.*killed", r"resource.*exhaust",
    )),
    ("dependency-failed", (
        r"dependenc(?:y|ies).*(?:fail|missing)", r"upstream.*(?:fail|not ready)",
        r"predecessor.*fail",
    )),
    ("data-quality", (
        r"data\s*quality", r"constraint.*violat", r"invalid\s+data",
        r"null.*not\s+allowed", r"schema.*mismatch",
    )),
    ("cdm-link-failure", (
        r"connection.*(?:refused|timeout|failed)", r"link.*(?:invalid|fail)",
        r"connector.*(?:error|fail)",
    )),
    ("sql-error", (
        r"syntax\s*error", r"parse\s*exception", r"semantic\s*exception",
        r"sqlstate", r"table.*(?:not found|does not exist)", r"column.*(?:not found|does not exist)",
    )),
)


def failed_nodes(instance: dict[str, Any] | None) -> list[dict[str, Any]]:
    nodes = instance.get("nodes", []) if isinstance(instance, dict) else []
    if not isinstance(nodes, list):
        return []
    return [
        node for node in nodes
        if isinstance(node, dict) and str(node.get("status", "")).lower() == "fail"
    ]


def engine_boundary(node_type: object) -> str:
    normalized = re.sub(r"[\s_-]+", "", str(node_type)).upper()
    return ENGINE_BOUNDARIES.get(normalized, "DataArtsStudio")


def classify_root_cause(node_type: object, log_text: str) -> str:
    normalized_type = re.sub(r"[\s_-]+", "", str(node_type)).upper()
    matches: list[str] = []
    for category, patterns in _RULES:
        if any(re.search(pattern, log_text, flags=re.IGNORECASE) for pattern in patterns):
            matches.append(category)
    if "CDM" in normalized_type and "cdm-link-failure" in matches:
        return "cdm-link-failure"
    if normalized_type in {"MRSSPARK", "MAPREDUCE", "MRSFLINKJOB", "MRSHETUENGINE"}:
        if "resource-insufficient" in matches:
            return "resource-insufficient"
        return "mrs-job-failure" if log_text.strip() else "unknown"
    if len(matches) == 1:
        return matches[0]
    if "sql-error" in matches and normalized_type in {"DLISQL", "DWSSQL", "HIVESQL", "SPARKSQL"}:
        return "sql-error"
    return "unknown"


def recommended_actions(category: str) -> list[dict[str, Any]]:
    if category == "sql-error":
        return [
            {"action": "rerun", "eligible": True, "prerequisite": "fix and validate the SQL error"},
            {"action": "backfill", "eligible": False, "reason": "no data-gap evidence"},
        ]
    if category == "data-quality":
        return [
            {"action": "backfill", "eligible": True, "prerequisite": "repair or replace invalid source data"},
            {"action": "rerun", "eligible": False, "reason": "source data must be repaired first"},
        ]
    if category == "dependency-failed":
        return [
            {"action": "dependency-release", "eligible": True, "prerequisite": "confirm upstream dependency recovery"},
            {"action": "rerun", "eligible": True, "prerequisite": "release dependency and verify upstream output"},
        ]
    if category in {"resource-insufficient", "cdm-link-failure", "mrs-job-failure"}:
        return [
            {"action": "rerun", "eligible": True, "prerequisite": f"resolve {category} and verify service health"},
            {"action": "backfill", "eligible": False, "reason": "no confirmed data gap"},
        ]
    return [
        {"action": "rerun", "eligible": False, "reason": "root cause evidence is insufficient"},
        {"action": "backfill", "eligible": False, "reason": "data gap is not established"},
    ]


def log_excerpt(log_text: str, credentials: Credentials | None, max_lines: int = 20) -> str:
    lines = [line.strip() for line in log_text.splitlines() if line.strip()]
    interesting = [
        line for line in lines
        if re.search(r"error|exception|failed|caused by|traceback|sqlstate", line, re.IGNORECASE)
    ]
    chosen = interesting[:max_lines] if interesting else lines[:max_lines]
    return redact("\n".join(chosen), credentials, limit=2000)


def normalize_tables(tables: Iterable[dict[str, Any]]) -> tuple[list[dict[str, str]], list[str], list[str]]:
    affected: list[dict[str, str]] = []
    inputs: list[str] = []
    outputs: list[str] = []
    seen: set[tuple[str, str]] = set()
    for table in tables:
        database = str(table.get("data_base") or table.get("database") or "").strip()
        table_name = str(table.get("table_name") or table.get("tableName") or "").strip()
        if not table_name:
            continue
        name = f"{database}.{table_name}" if database else table_name
        try:
            io_type = int(table.get("io_type", table.get("ioType", -1)))
        except (TypeError, ValueError):
            continue
        role = "input" if io_type == 0 else "output" if io_type == 1 else ""
        if not role or (name, role) in seen:
            continue
        seen.add((name, role))
        affected.append({"type": "table", "name": name, "role": role})
        (inputs if role == "input" else outputs).append(name)
    return affected, inputs, outputs
