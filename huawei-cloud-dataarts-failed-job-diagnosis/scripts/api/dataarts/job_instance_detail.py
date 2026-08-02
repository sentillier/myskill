"""B8 DGC ShowJobInstance."""
from __future__ import annotations

from typing import Any

from common.config import Config
from common.credentials import Credentials
from common.execution import Execution
from common.koocli import run_koocli


def call(
    config: Config, credentials: Credentials | None, profile: str | None
) -> tuple[dict[str, Any] | None, Execution]:
    payload, execution = run_koocli(
        "DGC",
        "ShowJobInstance",
        [
            f"--project_id={config.project_id}",
            f"--workspace={config.workspace_id}",
            f"--job_name={config.job_name}",
            f"--instance_id={config.instance_id}",
        ],
        region=config.region,
        credentials=credentials,
        profile=profile,
    )
    return (payload if isinstance(payload, dict) else None), execution

