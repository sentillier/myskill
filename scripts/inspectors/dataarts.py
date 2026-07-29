"""C1 DataArts 巡检编排。

Overview 先行路径：
  B1 ListFactoryTaskOverview → overview 计数 + 发现失败作业名
  → 确定作业名清单（用户提供优先，否则用 B1 发现的）
  → overview.fail==0 → 无失败，不调 B3
  → 对每个失败作业名调 B3 ListFactoryJobInstancesByName(status=fail) → D1 归一化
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


class ConfigError(Exception):
    """配置错误，应 exit 2。"""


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
    raise ConfigError 当作业名空且 overview 不可用。
    """
    incomplete_sources: list[str] = []
    anomalies: list[dict] = []
    overview: dict[str, int] = {}

    # 1. 先调 B1 overview
    overview, discovered_fail_jobs, meta = B1.call(config, executor, creds, execution)
    if meta.incomplete:
        incomplete_sources.append(f"dataarts:{config.workspace_id}:overview_failed")

    # 2. 确定作业名清单：用户提供优先，否则用 B1 发现的
    if config.dataarts_job_names:
        job_names = config.dataarts_job_names
    elif discovered_fail_jobs:
        job_names = discovered_fail_jobs
    else:
        # 两者都空
        if meta.incomplete:
            raise ConfigError(
                f"dataarts:{config.workspace_id}: no job names and overview unavailable. "
                "请在配置中提供 dataarts_job_names，或确保 ListFactoryTaskOverview 可用以自动发现失败作业。"
            )
        # overview 可用但无失败作业 → 无异常，正常返回
        return {"anomalies": anomalies, "incomplete_sources": incomplete_sources, "overview": overview}

    # 3. 对每个作业名调 B3 拉明细
    for job_name in job_names:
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
