"""E1 configuration loading and E2 validation."""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Config:
    region: str
    project_id: str
    workspace_id: str
    job_name: str
    instance_id: str
    job_id: str = ""
    plan_time: str = ""


def validate_config(raw: Any) -> Config:
    if not isinstance(raw, dict):
        raise ValueError("configuration root must be an object")
    required = ("region", "project_id", "workspace_id", "job_name", "instance_id")
    missing = [key for key in required if not str(raw.get(key, "")).strip()]
    if missing:
        raise ValueError(f"missing required fields: {', '.join(missing)}")
    for forbidden in ("ak", "sk", "access_key", "secret_key", "token", "password"):
        if forbidden in {str(key).lower() for key in raw}:
            raise ValueError("credentials must not be stored in the config")
    return Config(
        region=str(raw["region"]).strip(),
        project_id=str(raw["project_id"]).strip(),
        workspace_id=str(raw["workspace_id"]).strip(),
        job_name=str(raw["job_name"]).strip(),
        instance_id=str(raw["instance_id"]).strip(),
        job_id=str(raw.get("job_id", "")).strip(),
        plan_time=str(raw.get("plan_time", "")).strip(),
    )


def load_config(path: str | Path) -> Config:
    with Path(path).open(encoding="utf-8") as stream:
        return validate_config(json.load(stream))

