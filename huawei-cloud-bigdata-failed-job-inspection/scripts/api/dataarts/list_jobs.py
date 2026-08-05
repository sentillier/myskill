"""B2 DataArts 作业发现 — v2 ListFactoryJobs REST 签名。

REST: GET https://dayu.<region>.myhuaweicloud.com/v2/{project_id}/factory/jobs
      ?limit=1000&offset=<page_num>&job_type=BATCH&status=SCHEDULING
      header: workspace=<ws_id>
用 ApiGateway signer 做 AK/SK HMAC-SHA256 签名，绕过 KooCLI 分页限制。
offset 是页码（非记录偏移），步长 1。

三重筛选：job_type=BATCH（服务端）+ status=SCHEDULING（服务端+ last_instance_status=fail（客户端，预筛压缩 B3 调用数）。
返回 fail jobname 清单作为中间结果，不直接进入 B3。
"""
from __future__ import annotations

from typing import Any

import requests

from common.credentials import Credentials
from common.config import Config
from common.fallback import execute_with_fallback, ExecutionMeta
from common.fields import value
from common.apig_signer import signer as apig_signer

OPERATION = "ListFactoryJobs"
PAGE_SIZE = 1000
TARGET_STATUS = "SCHEDULING"
TARGET_LAST_INSTANCE_STATUS = "fail"


def _rest_fn(config: Config, creds: Credentials, page_num: int) -> dict:
    host = f"dayu.{config.region}.myhuaweicloud.com"
    path = f"/v2/{config.project_id}/factory/jobs"
    query = f"limit={PAGE_SIZE}&offset={page_num}&job_type=BATCH&status={TARGET_STATUS}"
    url = f"https://{host}{path}?{query}"
    headers = {"host": host, "workspace": config.workspace_id}

    sig = apig_signer.Signer()
    sig.Key = creds.ak
    sig.Secret = creds.sk
    r = apig_signer.HttpRequest("GET", url, headers, "")
    sig.Sign(r)
    resp = requests.request("GET", url, headers=r.headers, data="", timeout=30)
    if resp.status_code != 200:
        raise RuntimeError(f"v2 ListFactoryJobs HTTP {resp.status_code}: {resp.text[:200]}")
    return resp.json()


def _extract_jobs(raw: Any) -> tuple[list[dict], int]:
    data = raw if isinstance(raw, dict) else {}
    jobs = data.get("jobs") or []
    if not isinstance(jobs, list):
        jobs = [jobs] if jobs else []
    total = value(data, "total", default=len(jobs))
    try:
        total = int(total)
    except (TypeError, ValueError):
        total = len(jobs)
    return jobs, total


def call(
    config: Config,
    executor: str,
    creds: Credentials,
    execution: list[ExecutionMeta],
    available_channels: set[str] | None = None,
) -> tuple[list[str], ExecutionMeta, bool]:
    """B2: 全量分页拉取 SCHEDULING BATCH 作业，客户端筛选 last_instance_status=fail。

    返回 (fail_job_names, meta, truncated)。
    - 服务端过滤：job_type=BATCH + status=SCHEDULING。
    - 客户端过滤：last_instance_status == "fail"（字段缺失视为非 fail，跳过）。
    - offset 是页码，步长 1，循环直到累计 >= total 或某页返回 0。
    - 需要 creds 持有真实 AK/SK（env 来源）；profile 来源的掩码不可用。
    - truncated=True 表示未拿全量（B2 失败或分页中断）。
    """
    fail_names: list[str] = []
    cumulative = 0
    page = 0
    truncated = False
    last_meta = ExecutionMeta(operation=OPERATION, incomplete=True)

    while True:
        payload, meta = execute_with_fallback(
            f"{OPERATION}:page={page}", executor, creds,
            api_fn=lambda: _rest_fn(config, creds, page),
            available_channels=available_channels,
        )
        execution.append(meta)
        last_meta = meta
        if not payload:
            break
        jobs, total = _extract_jobs(payload)
        cumulative += len(jobs)
        for j in jobs:
            name = value(j, "name", default="")
            lis = value(j, "last_instance_status", default="")
            if name and str(lis) == TARGET_LAST_INSTANCE_STATUS:
                fail_names.append(str(name))
        if not jobs or cumulative >= total:
            break
        page += 1

    if last_meta.incomplete and not fail_names:
        return [], last_meta, False
    truncated = last_meta.incomplete
    return fail_names, last_meta, truncated
