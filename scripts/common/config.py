"""E1 配置加载 + E2 配置校验。

不含凭证。校验 region/project_id/cluster/时间窗口/上限等，非法即 raise ValueError。
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any

MAX_WINDOW_MS = 31 * 24 * 3600 * 1000
DEFAULT_LONG_RUNNING_MS = 7_200_000
DEFAULT_MAX_JOBS = 100
DEFAULT_MAX_RECORDS = 500


@dataclass
class Config:
    region: str
    project_id: str
    workspace_id: str = ""
    dataarts_job_names: list[str] = field(default_factory=list)
    mrs_cluster_ids: list[str] = field(default_factory=list)
    cdm_cluster_ids: list[str] = field(default_factory=list)
    start_ms: int = 0
    end_ms: int = 0
    long_running_ms: int = DEFAULT_LONG_RUNNING_MS
    max_jobs: int = DEFAULT_MAX_JOBS
    max_records: int = DEFAULT_MAX_RECORDS
    endpoints: dict[str, str] = field(default_factory=dict)
    executor: str = "auto"

    def to_dict(self) -> dict[str, Any]:
        return {
            "region": self.region,
            "project_id": self.project_id,
            "workspace_id": self.workspace_id,
            "dataarts_job_names": self.dataarts_job_names,
            "mrs_cluster_ids": self.mrs_cluster_ids,
            "cdm_cluster_ids": self.cdm_cluster_ids,
            "start_ms": self.start_ms,
            "end_ms": self.end_ms,
            "long_running_ms": self.long_running_ms,
            "max_jobs": self.max_jobs,
            "max_records": self.max_records,
            "endpoints": self.endpoints,
            "executor": self.executor,
        }


def load_config(path: str) -> Config:
    """E1: 读 JSON 配置文件。"""
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    return validate_config(raw)


def _string_list(v: Any, name: str) -> list[str]:
    if v is None:
        return []
    if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
        raise ValueError(f"{name} must be a list of strings")
    return [x.strip() for x in v if x.strip()]


def validate_config(raw: dict[str, Any]) -> Config:
    """E2: 校验配置，非法即 raise ValueError。"""
    region = str(raw.get("region", "")).strip()
    project_id = str(raw.get("project_id", "")).strip()
    if not region:
        raise ValueError("region is required")
    if not project_id:
        raise ValueError("project_id is required")

    workspace_id = str(raw.get("workspace_id", "")).strip()
    dataarts_job_names = _string_list(raw.get("dataarts_job_names"), "dataarts_job_names")
    mrs_cluster_ids = _string_list(raw.get("mrs_cluster_ids"), "mrs_cluster_ids")
    cdm_cluster_ids = _string_list(raw.get("cdm_cluster_ids"), "cdm_cluster_ids")

    if not workspace_id and not mrs_cluster_ids and not cdm_cluster_ids:
        raise ValueError("at least one source required (workspace_id / mrs_cluster_ids / cdm_cluster_ids)")

    start_ms = int(raw.get("start_ms", 0))
    end_ms = int(raw.get("end_ms", 0))
    if start_ms <= 0 or end_ms <= 0:
        raise ValueError("start_ms and end_ms must be positive millisecond timestamps")
    if end_ms <= start_ms:
        raise ValueError("end_ms must be greater than start_ms")
    if end_ms - start_ms > MAX_WINDOW_MS:
        raise ValueError(f"window must be <= 31 days ({MAX_WINDOW_MS} ms)")

    long_running_ms = int(raw.get("long_running_ms", DEFAULT_LONG_RUNNING_MS))
    max_jobs = int(raw.get("max_jobs", DEFAULT_MAX_JOBS))
    max_records = int(raw.get("max_records", DEFAULT_MAX_RECORDS))
    if not (1 <= max_jobs <= 1000):
        raise ValueError("max_jobs must be 1-1000")
    if not (1 <= max_records <= 5000):
        raise ValueError("max_records must be 1-5000")

    endpoints = raw.get("endpoints", {}) or {}
    if not isinstance(endpoints, dict):
        raise ValueError("endpoints must be a dict")
    for k, v in endpoints.items():
        if k not in ("dataarts", "mrs", "cdm"):
            raise ValueError(f"endpoints key must be dataarts/mrs/cdm, got {k}")
        if not str(v).startswith("https://"):
            raise ValueError(f"endpoints[{k}] must be HTTPS origin")

    executor = str(raw.get("executor", "auto")).strip()
    if executor not in ("auto", "koocli", "sdk", "api"):
        raise ValueError("executor must be auto/koocli/sdk/api")

    return Config(
        region=region,
        project_id=project_id,
        workspace_id=workspace_id,
        dataarts_job_names=dataarts_job_names,
        mrs_cluster_ids=mrs_cluster_ids,
        cdm_cluster_ids=cdm_cluster_ids,
        start_ms=start_ms,
        end_ms=end_ms,
        long_running_ms=long_running_ms,
        max_jobs=max_jobs,
        max_records=max_records,
        endpoints=endpoints,
        executor=executor,
    )
