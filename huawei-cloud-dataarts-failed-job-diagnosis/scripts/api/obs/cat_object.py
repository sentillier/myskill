"""B11 read an OBS log object with ``hcloud OBS cat``."""
from __future__ import annotations

import subprocess
import time
from urllib.parse import urlparse

from common.credentials import Credentials, redact
from common.execution import Execution


def parse_obs_uri(uri: str) -> tuple[str, str]:
    parsed = urlparse(uri)
    if parsed.scheme.lower() != "obs" or not parsed.netloc or not parsed.path.lstrip("/"):
        raise ValueError("logPath must be an obs://bucket/object URI")
    return parsed.netloc, parsed.path.lstrip("/")


def call(
    log_path: str,
    credentials: Credentials | None = None,
    *,
    timeout: int = 60,
) -> tuple[str, Execution]:
    try:
        parse_obs_uri(log_path)
    except ValueError as exc:
        return "", Execution("hcloud OBS cat", False, 0, str(exc))

    command = ["hcloud", "OBS", "cat", log_path]
    started = time.monotonic()
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
    except (FileNotFoundError, subprocess.TimeoutExpired, OSError) as exc:
        duration = int((time.monotonic() - started) * 1000)
        return "", Execution(
            "hcloud OBS cat", False, duration, redact(exc, credentials)
        )

    duration = int((time.monotonic() - started) * 1000)
    if result.returncode:
        return "", Execution(
            "hcloud OBS cat",
            False,
            duration,
            redact(result.stderr or result.stdout, credentials),
        )
    if not result.stdout.strip():
        return "", Execution(
            "hcloud OBS cat", False, duration, "object did not contain readable log text"
        )
    return result.stdout, Execution("hcloud OBS cat", True, duration)
