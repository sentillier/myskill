"""A1 环境变量凭证加载 + A2 凭证脱敏 + G1/G2/G3 KooCLI profile 凭证。

5 对变量名兼容，第一对完整者胜出。AK/SK 仅从环境读取，不进 argv/配置/日志/报告。
G1/G2/G3: KooCLI profile 凭证加载、存在性检测、统一入口（profile 优先，env 回退）。
"""
from __future__ import annotations

import json
import os
import subprocess
from dataclasses import dataclass

CREDENTIAL_PAIRS = [
    ("HUAWEICLOUD_SDK_AK", "HUAWEICLOUD_SDK_SK"),
    ("HW_ACCESS_KEY", "HW_SECRET_KEY"),
    ("HUAWEI_CLOUD_AK", "HUAWEI_CLOUD_SK"),
    ("HWC_AK", "HWC_SK"),
    ("HUAWEI_AK", "HUAWEI_SK"),
]

TOKEN_NAMES = [
    "HUAWEICLOUD_SDK_SECURITY_TOKEN",
    "HW_SECURITY_TOKEN",
    "HUAWEI_CLOUD_SECURITY_TOKEN",
    "HWC_SECURITY_TOKEN",
]

DEFAULT_PROFILE = "default"
PROFILE_TIMEOUT = 10


@dataclass(frozen=True)
class Credentials:
    ak: str
    sk: str
    token: str | None = None
    source: str = "env"

    @property
    def complete(self) -> bool:
        return bool(self.ak) and bool(self.sk)


def load_credentials(env: dict[str, str] | None = None) -> Credentials | None:
    """A1: 按 5 对变量名优先级取第一个完整 AK/SK + token。无完整对返回 None。"""
    e = env if env is not None else os.environ
    for ak_name, sk_name in CREDENTIAL_PAIRS:
        ak = e.get(ak_name, "").strip()
        sk = e.get(sk_name, "").strip()
        if ak and sk:
            token = ""
            for t_name in TOKEN_NAMES:
                t = e.get(t_name, "").strip()
                if t:
                    token = t
                    break
            return Credentials(ak=ak, sk=sk, token=token or None, source="env")
    return None


def profile_exists(profile: str = DEFAULT_PROFILE) -> bool:
    """G2: 判断 KooCLI profile 是否已配置。

    `hcloud configure show --cli-profile=<name>` 非零退出或无 AK 视为不存在。
    不抛异常——这是探测函数。
    """
    try:
        proc = subprocess.run(
            ["hcloud", "configure", "show", f"--cli-profile={profile}", "--cli-output=json"],
            capture_output=True, text=True, timeout=PROFILE_TIMEOUT, check=False,
        )
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return False
    if proc.returncode != 0:
        return False
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return False
    ak = _extract_profile_ak(data)
    return bool(ak)


def load_profile_credentials(profile: str = DEFAULT_PROFILE) -> Credentials | None:
    """G1: 从 KooCLI profile 读 AK/SK + token。

    `hcloud configure show --cli-profile=<name> --cli-output=json` 返回配置 JSON。
    raises RuntimeError(redacted) on 非零退出/超时/JSON 解析失败。
    """
    try:
        proc = subprocess.run(
            ["hcloud", "configure", "show", f"--cli-profile={profile}", "--cli-output=json"],
            capture_output=True, text=True, timeout=PROFILE_TIMEOUT, check=False,
        )
    except subprocess.TimeoutExpired as e:
        raise RuntimeError(f"KooCLI configure timeout after {PROFILE_TIMEOUT}s: {redact(str(e))}")
    except FileNotFoundError as e:
        raise RuntimeError(f"hcloud not found: {redact(str(e))}")
    if proc.returncode != 0:
        raise RuntimeError(f"KooCLI configure exit {proc.returncode}: {redact(proc.stderr or proc.stdout)}")
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError as e:
        raise RuntimeError(f"KooCLI configure JSON parse failed: {redact(str(e))}; head={redact(proc.stdout[:200])}")
    ak = _extract_profile_ak(data)
    sk = _extract_profile_sk(data)
    token = _extract_profile_token(data)
    if not ak or not sk:
        return None
    return Credentials(ak=ak, sk=sk, token=token or None, source=f"profile:{profile}")


def _extract_profile_ak(data: dict) -> str:
    return str(data.get("access-key") or data.get("ak") or data.get("AK") or "").strip()


def _extract_profile_sk(data: dict) -> str:
    return str(data.get("secret-key") or data.get("sk") or data.get("SK") or "").strip()


def _extract_profile_token(data: dict) -> str:
    return str(data.get("security-token") or data.get("token") or "").strip()


def resolve_credentials(
    profile: str | None = None,
    env: dict[str, str] | None = None,
    prefer_profile: bool = True,
) -> tuple[Credentials | None, str]:
    """G3: 凭证统一入口。profile 优先（prefer_profile=True），env 回退。

    返回 (credentials, source_label)。都失败返回 (None, "missing")。
    profile 探测失败不抛异常，静默回退到 env。
    """
    if prefer_profile and profile:
        try:
            creds = load_profile_credentials(profile)
            if creds and creds.complete:
                return creds, f"profile:{profile}"
        except RuntimeError:
            pass
    creds = load_credentials(env)
    if creds and creds.complete:
        return creds, "env"
    return None, "missing"


_REDACT_MARKERS = ["AK", "SK", "TOKEN", "SECRET", "PASSWORD", "access", "secret", "token"]


def redact(text: str, creds: Credentials | None = None, limit: int = 2000) -> str:
    """把 AK/SK/token 替换为 **** 并截断。凭证值优先替换，再按关键词掩码。"""
    if text is None:
        return ""
    out = str(text)
    if creds is not None:
        for secret in (creds.ak, creds.sk, creds.token or ""):
            if secret and len(secret) >= 4:
                out = out.replace(secret, "****")
    for marker in _REDACT_MARKERS:
        if marker in out:
            for pair in CREDENTIAL_PAIRS + [tuple(TOKEN_NAMES[:2])]:
                for name in pair:
                    val = os.environ.get(name, "")
                    if val and len(val) >= 4 and val in out:
                        out = out.replace(val, "****")
    if len(out) > limit:
        out = out[:limit] + "...[truncated]"
    return out
