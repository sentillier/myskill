"""B10 DataArtsStudio ListJobInputOutputTables."""
from __future__ import annotations

from typing import Any

from common.config import Config
from common.credentials import Credentials
from common.execution import Execution
from common.koocli import run_koocli

LIMIT = 100


def call(
    config: Config, credentials: Credentials | None, profile: str | None
) -> tuple[list[dict[str, Any]], bool, Execution]:
    if not config.job_id:
        return [], False, Execution(
            "DataArtsStudio.ListJobInputOutputTables", False, 0,
            "job_id is required by the operation but absent from config",
        )
    payload, execution = run_koocli(
        "DataArtsStudio",
        "ListJobInputOutputTables",
        [
            f"--project_id={config.project_id}",
            f"--workspace={config.workspace_id}",
            f"--job_id={config.job_id}",
            "--io_type=2",
            "--offset=0",
            f"--limit={LIMIT}",
        ],
        region=config.region,
        credentials=credentials,
        profile=profile,
    )
    if not execution.ok or not isinstance(payload, dict):
        return [], False, execution
    tables = payload.get("tables") or []
    if not isinstance(tables, list):
        tables = []
    safe_tables = [table for table in tables if isinstance(table, dict)]
    try:
        total = int(payload.get("table_count", len(safe_tables)))
    except (TypeError, ValueError):
        total = len(safe_tables)
    return safe_tables, total > len(safe_tables), execution

