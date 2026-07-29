"""C1 DataArts 巡检编排。

精简形态（最小可闭环 demo）：
  B1 ListFactoryTaskOverview → overview 计数
  B3 ListFactoryJobInstancesByName (×job, status=fail) → 失败实例
  → D1 anomaly 构造 → 收集 incomplete
"""
from __future__ import annotations

from typing import Any

from common.credentials import Credentials
from common.config import Config
from common.fallback import ExecutionMeta
from common.fields import value
from normalize import anomaly
from api.dataarts import task_overview as B1
from api.dataarts import job_instances as B3

SERVICE = "DataArtsStudio"
DIAGNOSIS_ROUTE = "D-01"
STATUS_FAIL = "fail"


def _instance_times(rec: dict) -> tuple[int | None, int | None]:
    """从实例记录取开始/结束毫秒时间戳。"""
    start = value(rec, "start_time", "startTime", "plan_time", "planTime", "begin_time")
    end = value(rec, "end_time", "endTime", "actual_end_time", "actualTime")
    try:
        start = int(start) if start else None
    except (TypeError, ValueError):
        start = None
    try:
        end = int(end) if end else None
    except (TypeError, ValueError):
        end = None
    return start, end


def inspect(
    config: Config,
    executor: str,
    creds: Credentials,
    execution: list[ExecutionMeta],
) -> dict[str, Any]:
    """C1: DataArts 巡检编排。

    返回 {anomalies, incomplete_sources, overview}。
    """
    incomplete_sources: list[str] = []
    anomalies: list[dict] = []
    overview: dict[str, int] = {}

    if not config.dataarts_job_names:
        incomplete_sources.append(f"dataarts:{config.workspace_id}:no_job_names")
        return {"anomalies": anomalies, "incomplete_sources": incomplete_sources, "overview": overview}

    overview, meta = B1.call(config, executor, creds, execution)
    if meta.incomplete:
        incomplete_sources.append(f"dataarts:{config.workspace_id}:overview_failed")

    for job_name in config.dataarts_job_names:
        instances, imeta, truncated = B3.call(
            config, executor, creds, execution,
            job_name=job_name, status=STATUS_FAIL,
            min_plan_time=config.start_ms, max_plan_time=config.end_ms,
        )
        if imeta.incomplete:
            incomplete_sources.append(f"dataarts:{config.workspace_id}:{job_name}:instances_failed")
        if truncated:
            incomplete_sources.append(f"dataarts:{config.workspace_id}:{job_name}:truncated")

        for rec in instances:
            if not isinstance(rec, dict):
                continue
            start, end = _instance_times(rec)
            record_id = value(rec, "instance_id", "id", "instanceId", "plan_time", default="")
            anomalies.append(anomaly(
                service=SERVICE,
                resource_scope=config.workspace_id,
                job_name=job_name,
                record_id=str(record_id),
                status=STATUS_FAIL,
                start_ms=start,
                end_ms=end,
                diagnosis_route=DIAGNOSIS_ROUTE,
                record=rec,
            ))

        if len(anomalies) >= config.max_records:
            break

    return {"anomalies": anomalies, "incomplete_sources": incomplete_sources, "overview": overview}
