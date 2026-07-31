"""C1 DataArts 巡检编排。

Overview 先行路径：
  B1 ListFactoryTaskOverview → 实例状态总览计数（fail/success/running 等）
  → overview.fail==0 → 无失败实例，不调 B3，覆盖完整
  → 有作业名：对每个作业名调 B3 ListFactoryJobInstancesByName(status=fail) → 失败实例 → 按 job_name 聚合反推失败作业报告
  → 无作业名且 fail>0：无法反推具体作业，标 fail_without_job_names，覆盖不完整

作业没有"失败"状态，只有实例失败；B1 只给计数不给失败作业名。
B1 总览本身是有价值的巡检产出，不依赖 job_name。
作业名来源：用户提供 dataarts_job_names（B2 ListFactoryJobs 发现待后续扩展）。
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
    *,
    available_channels: set[str] | None = None,
) -> dict[str, Any]:
    """C1: DataArts 巡检编排。

    返回 {anomalies, incomplete_sources, overview}。
    无作业名时不 raise：fail==0 覆盖完整，fail>0 标 fail_without_job_names 覆盖不完整。
    """
    incomplete_sources: list[str] = []
    anomalies: list[dict] = []
    overview: dict[str, int] = {}

    # 1. 先调 B1 取实例状态总览计数
    overview, meta = B1.call(config, executor, creds, execution, available_channels=available_channels)
    if meta.incomplete:
        incomplete_sources.append(f"dataarts:{config.workspace_id}:overview_failed")

    # 2. fail==0 短路：B1 计数显示无失败实例则不调 B3，覆盖完整
    if overview.get("fail", 0) == 0 and not meta.incomplete:
        return {"anomalies": anomalies, "incomplete_sources": incomplete_sources, "overview": overview}

    # 3. 有失败实例但无作业名：无法反推具体作业，标覆盖不完整
    job_names = config.dataarts_job_names
    if not job_names:
        incomplete_sources.append(f"dataarts:{config.workspace_id}:fail_without_job_names")
        return {"anomalies": anomalies, "incomplete_sources": incomplete_sources, "overview": overview}

    # 4. 对每个作业名调 B3 拉失败实例，按 job_name 聚合反推失败作业
    for job_name in job_names:
        instances, imeta, truncated = B3.call(
            config, executor, creds, execution,
            job_name=job_name, status=STATUS_FAIL,
            min_plan_time=config.start_ms, max_plan_time=config.end_ms,
            available_channels=available_channels,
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
