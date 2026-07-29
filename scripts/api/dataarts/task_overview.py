"""B1 DataArts 任务总览 — ListFactoryTaskOverview。

KooCLI: hcloud DataArtsStudio ListFactoryTaskOverview --workspace=<id> --query_days=today|all --is_own=false
产出 summary.dataarts_task_overview（fail/success/running 等计数）。
同时从返回记录中提取 fail>0 的作业名，作为发现失败作业的来源。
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


def _extract_overview(raw: Any) -> tuple[dict[str, int], list[str]]:
    """从原始响应提取安全计数字段和失败作业名。

    返回 (overview, job_names_with_fail)。
    每条记录含 task_name/job_name + 各状态计数，fail>0 的作业名收集起来。
    """
    data = raw if isinstance(raw, dict) else {}
    items = data.get("task_statistics_overview") or data.get("list") or data.get("data") or []
    if isinstance(items, dict):
        items = [items]
    overview: dict[str, int] = {}
    fail_jobs: list[str] = []
    for item in items:
        if not isinstance(item, dict):
            continue
        for f in OVERVIEW_FIELDS:
            v = value(item, f, f.replace("_", "-"), default=0)
            if v:
                overview[f] = int(v) + overview.get(f, 0)
        fail_count = value(item, "fail", default=0)
        try:
            fail_count = int(fail_count)
        except (TypeError, ValueError):
            fail_count = 0
        if fail_count > 0:
            job_name = value(item, "task_name", "job_name", "jobName", "name", default="")
            if job_name and job_name not in fail_jobs:
                fail_jobs.append(str(job_name))
    return overview, fail_jobs


def call(
    config: Config,
    executor: str,
    creds: Credentials,
    execution: list[ExecutionMeta],
) -> tuple[dict[str, int], list[str], ExecutionMeta]:
    """B1: 取任务总览计数 + 失败作业名。返回 (overview, job_names_with_fail, meta)。"""
    payload, meta = execute_with_fallback(
        OPERATION, executor, creds,
        koocli_fn=lambda: _koocli_fn(config, creds),
    )
    execution.append(meta)
    if not payload:
        return {}, [], meta
    overview, fail_jobs = _extract_overview(payload)
    return overview, fail_jobs, meta
