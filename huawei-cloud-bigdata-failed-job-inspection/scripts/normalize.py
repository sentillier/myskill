"""D1 anomaly 构造 + D2 ISO 时间 + D3 时长 + severity。

把原始记录归一化为 output-format.md allowlist 的安全字段 dict。
"""
from __future__ import annotations

from datetime import datetime, timezone, timedelta
from typing import Any

from common.fields import value

SHANGHAI_TZ = timezone(timedelta(hours=8))

SEVERITY: dict[str, int] = {
    "fail": 100,
    "FAILED": 100,
    "running-exception": 95,
    "KILLED": 90,
    "manual-stop": 90,
    "UNKNOWN": 85,
    "freeze": 80,
    "pause": 75,
    "skip-by-depend": 70,
    "RUNNING": 60,
    "running": 60,
    "ACCEPTED": 55,
    "waiting": 55,
    "BOOTING": 50,
}

ALLOWLIST_FIELDS = (
    "service",
    "resource_scope",
    "job_name",
    "record_id",
    "status",
    "severity",
    "start_time_ms",
    "start_time_asia_shanghai",
    "end_time_ms",
    "end_time_asia_shanghai",
    "duration_ms",
    "diagnosis_route",
)


def _iso(ms: int | None) -> str | None:
    """D2: ms → Asia/Shanghai ISO。空返回 None。"""
    if not ms or ms <= 0:
        return None
    return datetime.fromtimestamp(ms / 1000, tz=SHANGHAI_TZ).isoformat()


def _duration(start_ms: int | None, end_ms: int | None) -> int:
    """D3: end-start，负数或空返回 0。"""
    if not start_ms or not end_ms:
        return 0
    return max(0, end_ms - start_ms)


def anomaly(
    service: str,
    resource_scope: str,
    job_name: str,
    record_id: str,
    status: str,
    start_ms: int | None,
    end_ms: int | None,
    diagnosis_route: str,
    record: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """D1: 构造归一化 anomaly dict，仅含 allowlist 字段。"""
    rec = record or {}
    return {
        "service": service,
        "resource_scope": resource_scope,
        "job_name": job_name or value(rec, "job_name", "jobName", default=""),
        "record_id": str(record_id or value(rec, "instance_id", "id", "job_execution_id", default="")),
        "status": status,
        "severity": SEVERITY.get(status, 0),
        "start_time_ms": start_ms or 0,
        "start_time_asia_shanghai": _iso(start_ms),
        "end_time_ms": end_ms or 0,
        "end_time_asia_shanghai": _iso(end_ms),
        "duration_ms": _duration(start_ms, end_ms),
        "diagnosis_route": diagnosis_route,
    }
