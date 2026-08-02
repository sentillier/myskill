"""B11 OBS ShowObject adapter.

KooCLI 7.2.12 does not expose this operation. Keeping the adapter makes the
unsupported capability observable and allows future KooCLI versions to work
without changing diagnosis/report code.
"""
from __future__ import annotations

import base64
from typing import Any
from urllib.parse import urlparse

from common.config import Config
from common.credentials import Credentials
from common.execution import Execution
from common.koocli import run_koocli


def parse_obs_uri(uri: str) -> tuple[str, str]:
    parsed = urlparse(uri)
    if parsed.scheme.lower() != "obs" or not parsed.netloc or not parsed.path.lstrip("/"):
        raise ValueError("logPath must be an obs://bucket/object URI")
    return parsed.netloc, parsed.path.lstrip("/")


def _body(payload: Any) -> str:
    if isinstance(payload, str):
        return payload
    if not isinstance(payload, dict):
        return ""
    for key in ("body", "content", "data", "object"):
        value = payload.get(key)
        if isinstance(value, str):
            if payload.get("is_base64") or payload.get("base64Encoded"):
                try:
                    return base64.b64decode(value).decode("utf-8", errors="replace")
                except (ValueError, TypeError):
                    return ""
            return value
    return ""


def call(
    config: Config,
    log_path: str,
    credentials: Credentials | None,
    profile: str | None,
) -> tuple[str, Execution]:
    try:
        bucket, key = parse_obs_uri(log_path)
    except ValueError as exc:
        return "", Execution("OBS.ShowObject", False, 0, str(exc))
    payload, execution = run_koocli(
        "OBS",
        "ShowObject",
        [f"--bucket={bucket}", f"--key={key}"],
        region=config.region,
        credentials=credentials,
        profile=profile,
    )
    if not execution.ok:
        return "", execution
    body = _body(payload)
    if not body:
        return "", Execution(
            execution.operation, False, execution.duration_ms,
            "object response did not contain readable log text",
        )
    return body, execution

