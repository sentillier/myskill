"""A3 KooCLI 子进程执行 + A4 环境注入。

拼 `hcloud <Service> <Operation> --cli-output=json`，subprocess 跑，解析 JSON。
AK/SK/token 通过子进程 env 传递，不在命令行暴露。
profile-only 路径（creds is None）通过 profile_name 参数传 --cli-profile。
"""
from __future__ import annotations

import json
import os
import subprocess
from typing import Any

from .credentials import Credentials, redact

DEFAULT_TIMEOUT = 60
CONFIG_TIMEOUT = 10


def configure_cli_language(timeout: int = CONFIG_TIMEOUT) -> None:
    """无条件将 KooCLI 全局语言设为 cn，不做读取或设置后确认。"""
    command = ["hcloud", "configure", "set", "--cli-lang=cn"]
    try:
        proc = subprocess.run(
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
            f"KooCLI language configuration failed: {redact(str(exc))}"
        ) from exc
    if proc.returncode != 0:
        raise RuntimeError(
            "KooCLI language configuration failed: "
            f"{redact(proc.stderr or proc.stdout)}"
        )


def hcloud_environment(creds: Credentials | None, extra: dict[str, str] | None = None) -> dict[str, str]:
    """A4: 把 AK/SK/token 映射到子进程 env，继承当前 env。

    profile 来源或 creds 为 None 时不注入 env（KooCLI 自行从 profile 读取），
    避免覆盖 profile 配置。
    """
    env = dict(os.environ)
    if creds is not None and not creds.source.startswith("profile:"):
        env["HUAWEICLOUD_SDK_AK"] = creds.ak
        env["HUAWEICLOUD_SDK_SK"] = creds.sk
        if creds.token:
            env["HUAWEICLOUD_SDK_SECURITY_TOKEN"] = creds.token
    if extra:
        env.update(extra)
    return env


def _profile_arg(creds: Credentials | None, profile_name: str | None = None) -> list[str]:
    """若凭证来自 profile 或显式指定 profile_name，返回 --cli-profile=<name> 参数。"""
    if creds is not None and creds.source.startswith("profile:"):
        return [f"--cli-profile={creds.source.split(':', 1)[1]}"]
    if profile_name:
        return [f"--cli-profile={profile_name}"]
    return []


def run_koocli(
    args: list[str],
    creds: Credentials | None,
    timeout: int = DEFAULT_TIMEOUT,
    region: str | None = None,
    profile_name: str | None = None,
) -> dict[str, Any]:
    """A3: 执行 hcloud 子进程，返回解析后的 JSON dict。

    raises RuntimeError(redacted) on 非零退出/超时/JSON 解析失败。
    profile_name 用于 creds is None 的 profile-only 路径。
    """
    cmd = ["hcloud"] + list(args) + ["--cli-output=json"]
    cmd += _profile_arg(creds, profile_name)
    if region:
        cmd += [f"--cli-region={region}"]
    env = hcloud_environment(creds)
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            env=env,
            check=False,
        )
    except subprocess.TimeoutExpired as e:
        raise RuntimeError(f"KooCLI timeout after {timeout}s: {redact(str(e), creds)}")
    if proc.returncode != 0:
        raise RuntimeError(
            f"KooCLI exit {proc.returncode}: {redact(proc.stderr or proc.stdout, creds)}"
        )
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError as e:
        raise RuntimeError(
            f"KooCLI JSON parse failed: {redact(str(e), creds)}; head={redact(proc.stdout[:200], creds)}"
        )
