"""A1/A2/F1/G2/G3 credential gate and redaction."""
from __future__ import annotations

import json
import os
import re
import subprocess
from dataclasses import dataclass
from typing import Mapping

CREDENTIAL_PAIRS = (
    ("HUAWEICLOUD_SDK_AK", "HUAWEICLOUD_SDK_SK"),
    ("HUAWEI_CLOUD_ACCESS_KEY_ID", "HUAWEI_CLOUD_SECRET_ACCESS_KEY"),
    ("HW_ACCESS_KEY", "HW_SECRET_KEY"),
    ("HUAWEI_CLOUD_AK", "HUAWEI_CLOUD_SK"),
    ("HWC_AK", "HWC_SK"),
    ("HUAWEI_AK", "HUAWEI_SK"),
)
TOKEN_NAMES = (
    "HUAWEICLOUD_SDK_SECURITY_TOKEN",
    "HUAWEI_CLOUD_SECURITY_TOKEN",
    "HW_SECURITY_TOKEN",
    "HWC_SECURITY_TOKEN",
)
PROFILE_AK_FIELDS = ("access-key", "accessKeyId", "access_key", "ak", "AK")


@dataclass(frozen=True)
class Credentials:
    ak: str
    sk: str
    token: str = ""


def load_credentials(env: Mapping[str, str] | None = None) -> Credentials | None:
    values = os.environ if env is None else env
    for ak_name, sk_name in CREDENTIAL_PAIRS:
        ak = values.get(ak_name, "").strip()
        sk = values.get(sk_name, "").strip()
        if ak and sk:
            token = next((values.get(name, "").strip() for name in TOKEN_NAMES if values.get(name, "").strip()), "")
            return Credentials(ak, sk, token)
    return None


def profile_exists(profile: str) -> bool:
    try:
        result = subprocess.run(
            ["hcloud", "configure", "show", f"--cli-profile={profile}", "--cli-output=json"],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
            timeout=10, check=False,
        )
        if result.returncode:
            return False
        data = json.loads(result.stdout)
        return any(str(data.get(key, "")).strip() for key in PROFILE_AK_FIELDS)
    except (FileNotFoundError, subprocess.TimeoutExpired, json.JSONDecodeError):
        return False


def resolve_credentials(
    profile: str | None = None, env: Mapping[str, str] | None = None
) -> tuple[Credentials | None, str, set[str]]:
    if profile:
        if profile_exists(profile):
            return None, f"profile:{profile}", {"koocli"}
        return None, f"profile:{profile}", set()
    credentials = load_credentials(env)
    if credentials:
        return credentials, "env", {"koocli"}
    return None, "missing", set()


_SENSITIVE_ASSIGNMENT = re.compile(
    r"(?i)(access[_ -]?key|secret[_ -]?key|security[_ -]?token|password|token|ak|sk)"
    r"(\s*[:=]\s*)([^\s,;]+)"
)


def redact(value: object, credentials: Credentials | None = None, limit: int = 2000) -> str:
    text = str(value)
    if credentials:
        for secret in (credentials.ak, credentials.sk, credentials.token):
            if secret:
                text = text.replace(secret, "****")
    for name in (*[item for pair in CREDENTIAL_PAIRS for item in pair], *TOKEN_NAMES):
        secret = os.environ.get(name, "")
        if secret:
            text = text.replace(secret, "****")
    text = _SENSITIVE_ASSIGNMENT.sub(r"\1\2****", text)
    return text if len(text) <= limit else text[:limit] + "...[truncated]"
