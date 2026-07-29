"""A12 三通道 fallback 编排。

每操作独立按 KooCLI → SDK → API 顺序尝试。最小集只实现 KooCLI 通道 + 元数据记录，
SDK/API 通道为后续扩展占位。

execute_with_fallback 统一产出 execution 元数据（选中通道、attempts、耗时、incomplete），
喂给报告装配的 execution 段与 coverage 判定。
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Callable

from .credentials import Credentials, CredentialConfigError, redact

CHANNEL_KOOCLI = "koocli"
CHANNEL_SDK = "sdk"
CHANNEL_API = "api"
ALL_CHANNELS = {CHANNEL_KOOCLI, CHANNEL_SDK, CHANNEL_API}

_CHANNEL_UNAVAILABLE_MSG = (
    "SDK/REST 通道需要真实 AK/SK，KooCLI profile 的掩码不可用；"
    "请设置环境变量 HUAWEICLOUD_SDK_AK/SK，或保持 --executor koocli 仅走 KooCLI 通道。"
)


@dataclass
class Attempt:
    channel: str
    ok: bool
    error: str = ""
    duration_ms: int = 0


@dataclass
class ExecutionMeta:
    operation: str
    channel: str = ""
    ok: bool = False
    incomplete: bool = False
    attempts: list[Attempt] = field(default_factory=list)
    duration_ms: int = 0

    def to_dict(self) -> dict[str, Any]:
        return {
            "operation": self.operation,
            "channel": self.channel,
            "ok": self.ok,
            "incomplete": self.incomplete,
            "attempts": [
                {"channel": a.channel, "ok": a.ok, "error": a.error, "duration_ms": a.duration_ms}
                for a in self.attempts
            ],
            "duration_ms": self.duration_ms,
        }


def execute_with_fallback(
    operation: str,
    executor: str,
    creds: Credentials,
    koocli_fn: Callable[[], Any] | None = None,
    sdk_fn: Callable[[], Any] | None = None,
    api_fn: Callable[[], Any] | None = None,
    available_channels: set[str] | None = None,
) -> tuple[Any, ExecutionMeta]:
    """按 executor 指定通道顺序尝试，返回 (payload, meta)。

    executor:
      - "auto": koocli → sdk → api（仅尝试 available_channels 内的通道）
      - "koocli"/"sdk"/"api": 仅指定通道，失败即 incomplete
    available_channels: 凭证门判定的可用通道集合。None 视为全通道可用（测试/mock 场景）。
    显式指定通道不在 available_channels 内 → 抛 CredentialConfigError（exit 2）。
    auto 模式下 available_channels 为空集 → 抛 CredentialConfigError。
    返回第一个成功的 payload；全失败返回 (None, meta(incomplete=True))。
    """
    channels = available_channels if available_channels is not None else set(ALL_CHANNELS)

    if executor == "auto":
        order = [(CHANNEL_KOOCLI, koocli_fn), (CHANNEL_SDK, sdk_fn), (CHANNEL_API, api_fn)]
        order = [(c, fn) for c, fn in order if c in channels]
        if not order:
            raise CredentialConfigError(_CHANNEL_UNAVAILABLE_MSG)
    elif executor == CHANNEL_KOOCLI:
        if CHANNEL_KOOCLI not in channels:
            raise CredentialConfigError(_CHANNEL_UNAVAILABLE_MSG)
        order = [(CHANNEL_KOOCLI, koocli_fn)]
    elif executor == CHANNEL_SDK:
        if CHANNEL_SDK not in channels:
            raise CredentialConfigError(_CHANNEL_UNAVAILABLE_MSG)
        order = [(CHANNEL_SDK, sdk_fn)]
    elif executor == CHANNEL_API:
        if CHANNEL_API not in channels:
            raise CredentialConfigError(_CHANNEL_UNAVAILABLE_MSG)
        order = [(CHANNEL_API, api_fn)]
    else:
        if CHANNEL_KOOCLI not in channels:
            raise CredentialConfigError(_CHANNEL_UNAVAILABLE_MSG)
        order = [(CHANNEL_KOOCLI, koocli_fn)]

    meta = ExecutionMeta(operation=operation)
    t0 = time.monotonic()
    for channel, fn in order:
        if fn is None:
            continue
        att = Attempt(channel=channel, ok=False)
        t1 = time.monotonic()
        try:
            payload = fn()
            att.ok = True
            att.duration_ms = int((time.monotonic() - t1) * 1000)
            meta.attempts.append(att)
            meta.channel = channel
            meta.ok = True
            meta.duration_ms = int((time.monotonic() - t0) * 1000)
            return payload, meta
        except Exception as e:
            att.duration_ms = int((time.monotonic() - t1) * 1000)
            att.error = redact(str(e), creds)[:500]
            meta.attempts.append(att)
    meta.incomplete = True
    meta.duration_ms = int((time.monotonic() - t0) * 1000)
    return None, meta
