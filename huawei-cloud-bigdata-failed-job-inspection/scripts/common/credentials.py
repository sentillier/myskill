"""A1 环境变量凭证加载 + A2 凭证脱敏 + G2/G3 KooCLI profile 存在性检测 + 统一入口。

5 对变量名兼容，第一对完整者胜出。AK/SK 仅从环境读取，不进 argv/配置/日志/报告。
KooCLI profile JSON 对密钥做掩码，不是 AK/SK 的合法来源；profile 仅作存在性检测，
存在则 KooCLI 通道可用（hcloud 自行从 profile 读取），SDK/REST 通道需要 env 真实 AK/SK。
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

ALL_CHANNELS = {"koocli", "sdk", "api"}
KOOCLI_ONLY = {"koocli"}

# KooCLI configure show JSON 中 AK 可能的字段名（掩码值也算"已配置"）
_PROFILE_AK_FIELDS = ("access-key", "accessKeyId", "access_key", "ak", "AK")


class CredentialConfigError(Exception):
    """凭证/通道配置错误，应 exit 2。"""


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


def _profile_has_ak(data: dict) -> bool:
    """KooCLI profile JSON 中 AK 字段是否非空（掩码值也算已配置）。"""
    for field in _PROFILE_AK_FIELDS:
        v = data.get(field)
        if v and str(v).strip():
            return True
    return False


def profile_exists(profile: str = DEFAULT_PROFILE) -> bool:
    """G2: 判断 KooCLI profile 是否已配置（纯存在性检查，不取值）。

    `hcloud configure show --cli-profile=<name> --cli-output=json` 非零退出/超时/
    JSON 解析失败/AK 字段空 → False。AK 字段非空（掩码也算）→ True。
    不抛异常——这是探测函数。
    """
    try:
        proc = subprocess.run(
            ["hcloud", "configure", "show", f"--cli-profile={profile}", "--cli-output=json"],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
            timeout=PROFILE_TIMEOUT, check=False,
        )
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return False
    if proc.returncode != 0:
        return False
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return False
    return _profile_has_ak(data)


def resolve_credentials(
    profile: str | None = None,
    env: dict[str, str] | None = None,
    prefer_profile: bool = True,
) -> tuple[Credentials | None, str, set[str]]:
    """G3: 凭证统一入口。返回 (credentials, source_label, available_channels)。

    - env AK/SK 完整 → (Credentials, "env", {"koocli","sdk","api"})。三通道全可用。
    - 仅 profile 存在、无 env AK/SK → (None, "profile:<name>", {"koocli"})。
      不构造伪 Credentials；KooCLI 通道由 hcloud 自行读 profile，SDK/REST 不可用。
    - 都没有 → (None, "missing", set())。
    env 完整时 env 胜出（env 提供真实可签名密钥）。
    """
    creds = load_credentials(env)
    if creds and creds.complete:
        return creds, "env", set(ALL_CHANNELS)
    if prefer_profile and profile and profile_exists(profile):
        return None, f"profile:{profile}", set(KOOCLI_ONLY)
    return None, "missing", set()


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
