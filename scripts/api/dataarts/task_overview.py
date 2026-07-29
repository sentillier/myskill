"""B1 DataArts 任务总览 — ListFactoryTaskOverview。

KooCLI: hcloud DataArtsStudio ListFactoryTaskOverview --workspace=<id> --query_days=today|all --is_own=false
只产出实例状态计数（fail/success/running 等聚合数），放入 summary.dataarts_task_overview。
不返回失败作业名——作业没有"失败"状态，只有实例失败；失败作业须由失败实例反推。
"""
from __future__ import annotations

from typing import Any

from common.credentials import Credentials
from common.config import Config
from common.fallback import execute_with_fallback, ExecutionMeta
from common.koocli import run_koocli
from common.fields import value

SERVICE = "DataArtsStudio"
OPERATION = "ListFactoryTaskOverview"

OVERVIEW_FIELDS = (
    "fail", "success", "running", "waiting", "pause",
    "manual_stop", "skip_by_depend", "freeze", "running_exception",
)

QUERY_DAYS_THRESHOLD_MS = 24 * 3600 * 1000


def _query_days(config: Config) -> str:
    return "today" if (config.end_ms - config.start_ms) <= QUERY_DAYS_THRESHOLD_MS else "all"


def _koocli_fn(config: Config, creds: Credentials) -> Any:
    args = [
        SERVICE, OPERATION,
        f"--workspace={config.workspace_id}",
        f"--query_days={_query_days(config)}",
        "--is_own=false",
    ]
    return run_koocli(args, creds, region=config.region)


def _extract_overview(raw: Any) -> dict[str, int]:
    """从原始响应提取安全状态计数字段，聚合为总览。不提取作业名。"""
    data = raw if isinstance(raw, dict) else {}
    items = data.get("task_statistics_overview") or data.get("list") or data.get("data") or []
    if isinstance(items, dict):
        items = [items]
    overview: dict[str, int] = {}
    for item in items:
        if not isinstance(item, dict):
            continue
        for f in OVERVIEW_FIELDS:
            v = value(item, f, f.replace("_", "-"), default=0)
            if v:
                overview[f] = int(v) + overview.get(f, 0)
    return overview


def call(
    config: Config,
    executor: str,
    creds: Credentials,
    execution: list[ExecutionMeta],
    available_channels: set[str] | None = None,
) -> tuple[dict[str, int], ExecutionMeta]:
    """B1: 取实例状态总览计数。返回 (overview, meta)。不返回失败作业名。"""
    payload, meta = execute_with_fallback(
        OPERATION, executor, creds,
        koocli_fn=lambda: _koocli_fn(config, creds),
        available_channels=available_channels,
    )
    execution.append(meta)
    if not payload:
        return {}, meta
    return _extract_overview(payload), meta
