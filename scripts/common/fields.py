"""A13 安全字段读取。

按别名序列从原始记录取第一个非空标量。是 output allowlist 的取数基础。
"""
from __future__ import annotations

from typing import Any, Sequence


def value(record: dict[str, Any] | None, *keys: str, default: Any = None) -> Any:
    """按别名序列取第一个非空标量。全空则返回 default。"""
    if not record:
        return default
    for k in keys:
        if k in record:
            v = record[k]
            if v is not None and v != "" and v != []:
                return v
    return default


def first_present(record: dict[str, Any] | None, keys: Sequence[str], default: Any = None) -> Any:
    """value 的 Sequence 版本。"""
    return value(record, *keys, default=default) if keys else default
