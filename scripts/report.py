"""D4 报告装配 + D5 plan 文档。

去重、排序、summary、coverage、allowlist、diagnosis_routes。
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone, timedelta
from typing import Any

from common.config import Config
from common.fallback import ExecutionMeta
from normalize import _iso

SHANGHAI_TZ = timezone(timedelta(hours=8))

DIAGNOSIS_ROUTES = {
    "DataArtsStudio": "D-01 DataArts batch job failure diagnosis",
    "MRS": "D-04 MRS job submission or execution failure diagnosis",
    "CDM": "D-06 CDM job failure diagnosis",
}


def _dedup_key(a: dict[str, Any]) -> tuple:
    return (a["service"], a["resource_scope"], a["job_name"], a["record_id"])


def _sort_key(a: dict[str, Any]) -> tuple:
    return (-a["severity"], -a["duration_ms"], a["service"], a["job_name"])


def build_report(
    config: Config,
    anomalies: list[dict[str, Any]],
    execution: list[ExecutionMeta],
    requested_sources: list[str],
    incomplete_sources: list[str],
    extra_summary: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """D4: 去重、排序、summary、coverage、allowlist、routes 一次性产出。"""
    deduped: dict[tuple, dict[str, Any]] = {}
    for a in anomalies:
        k = _dedup_key(a)
        if k not in deduped or a["severity"] > deduped[k]["severity"]:
            deduped[k] = a
    sorted_anomalies = sorted(deduped.values(), key=_sort_key)

    capped = sorted_anomalies[: config.max_records]
    truncated = len(sorted_anomalies) > config.max_records

    svc_dist = Counter(a["service"] for a in capped)
    status_dist = Counter(a["status"] for a in capped)

    any_incomplete = bool(incomplete_sources) or truncated
    for m in execution:
        if m.incomplete:
            any_incomplete = True

    summary: dict[str, Any] = {
        "total_anomalies": len(capped),
        "service_distribution": dict(svc_dist),
        "status_distribution": dict(status_dist),
    }
    if extra_summary:
        summary.update(extra_summary)

    return {
        "schema_version": "1.0",
        "scenario": "I-01",
        "read_write_level": "R0",
        "generated_at_asia_shanghai": datetime.now(tz=SHANGHAI_TZ).isoformat(),
        "inspection_window": {
            "start_ms": config.start_ms,
            "end_ms": config.end_ms,
            "start_asia_shanghai": _iso(config.start_ms),
            "end_asia_shanghai": _iso(config.end_ms),
        },
        "summary": summary,
        "anomalies": capped,
        "coverage": {
            "complete": not any_incomplete,
            "requested_sources": requested_sources,
            "incomplete_sources": incomplete_sources + (["truncated"] if truncated else []),
        },
        "execution": [m.to_dict() for m in execution],
        "diagnosis_routes": DIAGNOSIS_ROUTES,
    }


def plan_document(config: Config, requested_sources: list[str]) -> dict[str, Any]:
    """D5: --plan 模式输出，不调云。"""
    return {
        "schema_version": "1.0",
        "scenario": "I-01",
        "mode": "plan",
        "inspection_window": {
            "start_ms": config.start_ms,
            "end_ms": config.end_ms,
            "start_asia_shanghai": _iso(config.start_ms),
            "end_asia_shanghai": _iso(config.end_ms),
        },
        "requested_sources": requested_sources,
        "executor": config.executor,
        "max_records": config.max_records,
        "note": "plan mode: no cloud calls",
    }
