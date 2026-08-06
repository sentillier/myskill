"""B3 DataArts 作业实例查询 — ListFactoryJobInstancesByName。

KooCLI: hcloud DataArtsStudio ListFactoryJobInstancesByName --workspace=<id> --job_name=<n> --status=fail --min_plan_time=<ms> --max_plan_time=<ms> --limit=<n>
取指定作业指定状态的实例。limit≤1000，窗口≤1 个月。
"""
from __future__ import annotations

from typing import Any

from common.credentials import Credentials
from common.config import Config
from common.fallback import execute_with_fallback, ExecutionMeta
from common.koocli import run_koocli
from common.fields import value

SERVICE = "DataArtsStudio"
OPERATION = "ListFactoryJobInstancesByName"

INSTANCE_LIMIT = 1000


def _koocli_fn(
    config: Config, creds: Credentials,
    job_name: str, status: str, min_plan_time: int, max_plan_time: int, limit: int,
    profile_name: str | None = None,
) -> Any:
    args = [
        SERVICE, OPERATION,
        f"--workspace={config.workspace_id}",
        f"--job_name={job_name}",
        f"--status={status}",
        f"--min_plan_time={min_plan_time}",
        f"--max_plan_time={max_plan_time}",
        f"--limit={limit}",
    ]
    return run_koocli(args, creds, region=config.region, profile_name=profile_name)


def _extract_instances(raw: Any) -> tuple[list[dict], int]:
    """从原始响应提取实例列表与服务端 total。返回 (instances, total)。"""
    data = raw if isinstance(raw, dict) else {}
    instances = data.get("instances") or data.get("list") or data.get("data") or []
    if not isinstance(instances, list):
        instances = [instances] if instances else []
    total = value(data, "total", "count", "total_count", default=len(instances))
    try:
        total = int(total)
    except (TypeError, ValueError):
        total = len(instances)
    return instances, total


def call(
    config: Config,
    executor: str,
    creds: Credentials,
    execution: list[ExecutionMeta],
    job_name: str,
    status: str = "fail",
    min_plan_time: int | None = None,
    max_plan_time: int | None = None,
    limit: int = INSTANCE_LIMIT,
    available_channels: set[str] | None = None,
    profile_name: str | None = None,
) -> tuple[list[dict], ExecutionMeta, bool]:
    """B3: 取指定作业指定状态的实例。

    返回 (instances, meta, truncated)。
    truncated = 服务端 total > 已取条数（单页安全模式）。
    """
    spt = min_plan_time if min_plan_time is not None else config.start_ms
    ept = max_plan_time if max_plan_time is not None else config.end_ms
    payload, meta = execute_with_fallback(
        f"{OPERATION}:{job_name}:{status}", executor, creds,
        koocli_fn=lambda: _koocli_fn(config, creds, job_name, status, spt, ept, limit, profile_name),
        available_channels=available_channels,
    )
    execution.append(meta)
    if not payload:
        return [], meta, False
    instances, total = _extract_instances(payload)
    truncated = total > len(instances)
    return instances, meta, truncated
