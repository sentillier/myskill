"""B11 read an OBS log object with ``hcloud OBS cat``."""
from __future__ import annotations

import subprocess
import time
from urllib.parse import urlparse

from common.credentials import Credentials, redact
from common.execution import Execution

AUTHENTICATION = "authentication"
ACCESS_DENIED = "access-denied"
OBJECT_NOT_FOUND = "object-not-found"
ENDPOINT = "endpoint"
NETWORK = "network"
EMPTY_BODY = "empty-body"
OTHER = "other"

_ERROR_PATTERNS = (
    (
        OBJECT_NOT_FOUND,
        (
            "nosuchkey",
            "nosuchbucket",
            "no such object",
            "404 not found",
            "status code: 404",
            "对象不存在",
            "桶不存在",
        ),
    ),
    (
        ENDPOINT,
        (
            "invalidendpoint",
            "permanentredirect",
            "authorizationheadermalformed",
            "wrong region",
            "incorrect region",
            "region mismatch",
            "endpoint",
            "区域错误",
            "终端节点",
        ),
    ),
    (
        ACCESS_DENIED,
        (
            "accessdenied",
            "access denied",
            "forbidden",
            "403",
            "拒绝访问",
            "无权限",
        ),
    ),
    (
        AUTHENTICATION,
        (
            "invalidaccesskeyid",
            "signaturedoesnotmatch",
            "authenticationfailed",
            "invalid access key",
            "invalid credential",
            "credential not found",
            "credentials not found",
            "missing credential",
            "signature",
            "认证失败",
            "鉴权失败",
        ),
    ),
    (
        NETWORK,
        (
            "could not resolve",
            "name resolution",
            "connection refused",
            "connection reset",
            "connection timed out",
            "network is unreachable",
            "dial tcp",
            "dns",
            "连接超时",
            "连接失败",
            "网络不可达",
        ),
    ),
)


def parse_obs_uri(uri: str) -> tuple[str, str]:
    parsed = urlparse(uri)
    if parsed.scheme.lower() != "obs" or not parsed.netloc or not parsed.path.lstrip("/"):
        raise ValueError("logPath must be an obs://bucket/object URI")
    return parsed.netloc, parsed.path.lstrip("/")


def classify_error(message: str) -> str:
    normalized = message.casefold()
    for kind, patterns in _ERROR_PATTERNS:
        if any(pattern in normalized for pattern in patterns):
            return kind
    return OTHER


def call(
    log_path: str,
    credentials: Credentials | None = None,
    *,
    timeout: int = 60,
) -> tuple[str, Execution]:
    try:
        parse_obs_uri(log_path)
    except ValueError as exc:
        return "", Execution("hcloud OBS cat", False, 0, str(exc), OTHER)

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
    except subprocess.TimeoutExpired as exc:
        duration = int((time.monotonic() - started) * 1000)
        return "", Execution(
            "hcloud OBS cat",
            False,
            duration,
            redact(exc, credentials),
            NETWORK,
        )
    except (FileNotFoundError, OSError) as exc:
        duration = int((time.monotonic() - started) * 1000)
        message = redact(exc, credentials)
        return "", Execution(
            "hcloud OBS cat",
            False,
            duration,
            message,
            classify_error(message),
        )

    duration = int((time.monotonic() - started) * 1000)
    if result.returncode:
        message = redact(result.stderr or result.stdout, credentials)
        return "", Execution(
            "hcloud OBS cat",
            False,
            duration,
            message,
            classify_error(message),
        )
    if not result.stdout.strip():
        return "", Execution(
            "hcloud OBS cat",
            False,
            duration,
            "object did not contain readable log text",
            EMPTY_BODY,
        )
    return result.stdout, Execution("hcloud OBS cat", True, duration)
