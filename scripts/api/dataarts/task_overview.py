"""B1 DataArts 任务总览 — ListFactoryTaskOverview。

KooCLI: hcloud DataArtsStudio ListFactoryTaskOverview --workspace=<id> --query_days=today|all
产出 summary.dataarts_task_overview（fail/success/running 等计数）。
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
    ]
    return run_koocli(args, creds, region=config.region)


def _extract_overview(raw: Any) -> dict[str, int]:
    """从原始响应提取安全计数字段，丢弃其余。"""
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
) -> tuple[dict[str, int], ExecutionMeta]:
    """B1: 取任务总览计数。返回 (overview, meta)。"""
    payload, meta = execute_with_fallback(
        OPERATION, executor, creds,
        koocli_fn=lambda: _koocli_fn(config, creds),
    )
    execution.append(meta)
    overview = _extract_overview(payload) if payload else {}
    return overview, meta
