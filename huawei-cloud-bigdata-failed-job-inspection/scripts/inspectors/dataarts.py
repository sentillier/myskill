"""C1 DataArts 巡检编排。

Overview 先行路径：
  B1 ListFactoryTaskOverview → 实例状态总览计数（fail/success/running 等）
  → overview.fail==0 → 无失败实例，不调 B3，覆盖完整
  → 有作业名：对每个作业名调 B3 ListFactoryJobInstancesByName(status=fail) → 失败实例 → 按 job_name 聚合反推失败作业报告
  → 无作业名且 fail>0：走 B2 三重筛选发现 fail jobname 清单 → 提示是否进入 B3

作业没有"失败"状态，只有实例失败；B1 只给计数不给失败作业名。
B1 总览本身是有价值的巡检产出，不依赖 job_name。
作业名来源：用户提供 dataarts_job_names，或 B2 ListFactoryJobs REST 签名自动发现。
"""
from __future__ import annotations

import os
import sys
from typing import Any

from common.credentials import Credentials
from common.config import Config
from common.fallback import ExecutionMeta
from common.fields import value
from normalize import anomaly
from api.dataarts import task_overview as B1
from api.dataarts import job_instances as B3
from api.dataarts import list_jobs as B2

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


def _prompt_b2_then_b3(
    config: Config,
    creds: Credentials | None,
    cred_source: str,
    execution: list[ExecutionMeta],
    available_channels: set[str] | None,
    incomplete_sources: list[str],
) -> list[str]:
    """无作业名时走 B2 三重筛选产出 fail jobname 清单，提示是否进入 B3。

    AK/SK 需求：B2 走 v2 REST 签名通道，需要真实 AK/SK（env 来源）。
    KooCLI profile 的掩码不可用于 HMAC-SHA256 签名，仅 KooCLI profile 时 B2 不可用。
    三层关卡联合表达：
      1. creds is not None 且 cred_source == "env" → 有真实 AK/SK。
      2. available_channels 含 "api" → REST 通道未被凭证门关闭。
      3. executor in ("auto", "api") → 用户未显式锁定非 api 通道。
    """
    has_real_aksk = creds is not None and cred_source == "env"
    api_available = "api" in (available_channels or set()) and config.executor in ("auto", "api")
    if not has_real_aksk or not api_available:
        print(
            "检测到失败实例但未提供作业名。"
            "可通过 B2 自动发现 fail 作业（v2 ListFactoryJobs REST 签名），"
            "但需要真实 AK/SK 环境变量（KooCLI profile 的掩码不可用于 REST 签名）。",
            file=sys.stderr,
        )
        print(
            "请配置环境变量后重新运行：\n"
            "  export HUAWEICLOUD_SDK_AK=\"<your-ak>\"\n"
            "  export HUAWEICLOUD_SDK_SK=\"<your-sk>\"\n"
            "  python3 scripts/inspect_failed_jobs.py --config <config.json>",
            file=sys.stderr,
        )
        return []

    fail_names, b2_meta, b2_truncated = B2.call(
        config, config.executor, creds, execution,
        available_channels=available_channels,
    )
    if b2_meta.incomplete:
        incomplete_sources.append(f"dataarts:{config.workspace_id}:jobs_discovery_failed")
        return []
    if not fail_names:
        print("B2 未发现 last_instance_status=fail 的 SCHEDULING 批处理作业。", file=sys.stderr)
        return []

    print(f"B2 发现 {len(fail_names)} 个 fail 作业（last_instance_status=fail）：", file=sys.stderr)
    for n in fail_names:
        print(f"  - {n}", file=sys.stderr)
    est_b3 = len(fail_names) * 0.194
    print(f"预估 B3 耗时：{est_b3:.1f}s（{len(fail_names)} 作业 × 0.194s/作业）", file=sys.stderr)

    if not sys.stdin.isatty() or os.environ.get("I01_YES"):
        if os.environ.get("I01_YES") != "1":
            print("非交互式环境，跳过 B3。设置 I01_YES=1 以启用。", file=sys.stderr)
            return []
    else:
        answer = input("是否对这些作业查询失败实例（B3）？[y/N] ")
        if answer.lower() not in ("y", "yes"):
            return []

    if b2_truncated:
        incomplete_sources.append(f"dataarts:{config.workspace_id}:jobs_discovery_truncated")
    return fail_names[:config.max_jobs]


def inspect(
    config: Config,
    executor: str,
    creds: Credentials,
    execution: list[ExecutionMeta],
    *,
    available_channels: set[str] | None = None,
    cred_source: str = "missing",
    profile_name: str | None = None,
) -> dict[str, Any]:
    """C1: DataArts 巡检编排。

    返回 {anomalies, incomplete_sources, overview}。
    无作业名时不 raise：fail==0 覆盖完整，fail>0 走 B2 或标 fail_without_job_names。
    """
    incomplete_sources: list[str] = []
    anomalies: list[dict] = []
    overview: dict[str, int] = {}

    # 1. 先调 B1 取实例状态总览计数
    overview, meta = B1.call(
        config, executor, creds, execution,
        available_channels=available_channels, profile_name=profile_name,
    )
    if meta.incomplete:
        incomplete_sources.append(f"dataarts:{config.workspace_id}:overview_failed")

    # 2. fail==0 短路：B1 计数显示无失败实例则不调 B3，覆盖完整
    if overview.get("fail", 0) == 0 and not meta.incomplete:
        return {"anomalies": anomalies, "incomplete_sources": incomplete_sources, "overview": overview}

    # 3. 有失败实例：取作业名（用户提供或 B2 发现）
    job_names = config.dataarts_job_names
    if not job_names and overview.get("fail", 0) > 0:
        job_names = _prompt_b2_then_b3(
            config, creds, cred_source, execution, available_channels, incomplete_sources,
        )
        if not job_names and not any(
            s.endswith("jobs_discovery_failed") for s in incomplete_sources
        ):
            incomplete_sources.append(f"dataarts:{config.workspace_id}:fail_without_job_names")
            return {"anomalies": anomalies, "incomplete_sources": incomplete_sources, "overview": overview}

    # 4. 对每个作业名调 B3 拉失败实例，按 job_name 聚合反推失败作业
    for job_name in job_names:
        instances, imeta, truncated = B3.call(
            config, executor, creds, execution,
            job_name=job_name, status=STATUS_FAIL,
            min_plan_time=config.start_ms, max_plan_time=config.end_ms,
            available_channels=available_channels, profile_name=profile_name,
        )
        if imeta.incomplete:
            incomplete_sources.append(f"dataarts:{config.workspace_id}:{job_name}:instances_failed")
        if truncated:
            incomplete_sources.append(f"dataarts:{config.workspace_id}:{job_name}:truncated")

        for rec in instances:
            if not isinstance(rec, dict):
                continue
            start, end = _instance_times(rec)
            record_id = value(rec, "instance_id", "id", "instanceId", default="")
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
