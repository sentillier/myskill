"""A3 read-only KooCLI subprocess adapter."""
from __future__ import annotations

import json
import os
import subprocess
import time
from typing import Any

from common.credentials import Credentials, redact
from common.execution import Execution

_FORBIDDEN = (
    "create", "update", "delete", "start", "stop", "retry", "restore",
    "run", "cancel", "import", "export",
)
CONFIG_TIMEOUT = 10


def configure_cli_language(timeout: int = CONFIG_TIMEOUT) -> None:
    """Set the global KooCLI language to cn without reading it back."""
    command = ["hcloud", "configure", "set", "--cli-lang=cn"]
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
    except (FileNotFoundError, subprocess.TimeoutExpired) as exc:
        raise RuntimeError(
            f"KooCLI language configuration failed: {redact(exc)}"
        ) from exc
    if result.returncode:
        raise RuntimeError(
            "KooCLI language configuration failed: "
            f"{redact(result.stderr or result.stdout)}"
        )


def _environment(credentials: Credentials | None) -> dict[str, str]:
    env = dict(os.environ)
    if credentials:
        env["HUAWEICLOUD_SDK_AK"] = credentials.ak
        env["HUAWEICLOUD_SDK_SK"] = credentials.sk
        if credentials.token:
            env["HUAWEICLOUD_SDK_SECURITY_TOKEN"] = credentials.token
    return env


def run_koocli(
    service: str,
    operation: str,
    parameters: list[str],
    *,
    region: str,
    credentials: Credentials | None,
    profile: str | None,
    timeout: int = 60,
) -> tuple[Any | None, Execution]:
    lowered = operation.lower()
    if any(word in lowered for word in _FORBIDDEN):
        raise ValueError(f"write-capable operation rejected: {operation}")
    command = ["hcloud", service, operation, *parameters, "--cli-output=json", f"--cli-region={region}"]
    if profile:
        command.append(f"--cli-profile={profile}")
    started = time.monotonic()
    try:
        result = subprocess.run(
            command, capture_output=True, text=True, encoding="utf-8",
            errors="replace", timeout=timeout,
            env=_environment(credentials), check=False,
        )
        duration = int((time.monotonic() - started) * 1000)
        if result.returncode:
            error = redact(result.stderr or result.stdout, credentials)
            return None, Execution(f"{service}.{operation}", False, duration, error)
        try:
            return json.loads(result.stdout), Execution(f"{service}.{operation}", True, duration)
        except json.JSONDecodeError as exc:
            return None, Execution(
                f"{service}.{operation}", False, duration,
                redact(f"invalid JSON response: {exc}", credentials),
            )
    except (FileNotFoundError, subprocess.TimeoutExpired) as exc:
        duration = int((time.monotonic() - started) * 1000)
        return None, Execution(
            f"{service}.{operation}", False, duration, redact(exc, credentials)
        )
