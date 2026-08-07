"""E3 CLI 参数解析 + E4 主编排。

状态机：凭证门 → 配置 → plan/巡检 → 报告 → 退出码。
退出码：0 完整 / 2 凭证配置错 / 3 覆盖不完整。
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common.credentials import resolve_credentials, CredentialConfigError
from common.config import load_config
from common.fallback import ExecutionMeta
from common.koocli import configure_cli_language
from report import build_report, plan_document


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """E3: 接受 --config/--executor/--output/--plan。"""
    p = argparse.ArgumentParser(description="I-01 failed job inspection")
    p.add_argument("--config", required=True, help="path to config JSON")
    p.add_argument("--executor", default=None, help="auto/koocli/sdk/api (overrides config)")
    p.add_argument("--output", default=None, help="output JSON path (default stdout)")
    p.add_argument("--plan", action="store_true", help="print plan without calling cloud")
    p.add_argument("--profile", default=None, help="KooCLI profile name (default: env vars)")
    return p.parse_args(argv)


def _requested_sources(config) -> list[str]:
    sources = []
    if config.workspace_id:
        sources.append(f"dataarts:{config.workspace_id}")
    for cid in config.mrs_cluster_ids:
        sources.append(f"mrs:{cid}")
    for cid in config.cdm_cluster_ids:
        sources.append(f"cdm:{cid}")
    return sources


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    try:
        config = load_config(args.config)
    except (OSError, ValueError) as e:
        print(f"ERROR: config invalid: {e}", file=sys.stderr)
        return 2
    if args.executor:
        config.executor = args.executor

    if args.plan:
        report = plan_document(config, _requested_sources(config))
        _emit(report, args.output)
        return 0

    try:
        configure_cli_language()
    except RuntimeError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2

    creds, cred_source, channels = resolve_credentials(profile=args.profile)
    if not channels:
        print("ERROR: credentials not found (env or profile)", file=sys.stderr)
        print("方式一（环境变量）：HUAWEICLOUD_SDK_AK/SK 等任一对", file=sys.stderr)
        print("方式二（KooCLI profile）：", file=sys.stderr)
        print("  hcloud configure set --cli-profile=myprofile --cli-mode=AKSK --cli-region=cn-east-3 --cli-access-key=AK --cli-secret-key=SK", file=sys.stderr)
        print(f"  配好后用 --profile myprofile 调用", file=sys.stderr)
        return 2

    anomalies: list[dict] = []
    execution: list[ExecutionMeta] = []
    incomplete_sources: list[str] = []
    extra_summary: dict[str, Any] = {}

    # DataArts 巡检
    if config.workspace_id:
        try:
            from inspectors.dataarts import inspect as inspect_dataarts
            from inspectors.dataarts import ConfigError
            result = inspect_dataarts(
                config, config.executor, creds, execution,
                available_channels=channels,
                cred_source=cred_source,
                profile_name=args.profile,
            )
            anomalies.extend(result.get("anomalies", []))
            incomplete_sources.extend(result.get("incomplete_sources", []))
            overview = result.get("overview")
            if overview:
                extra_summary["dataarts_task_overview"] = overview
        except CredentialConfigError as e:
            print(f"ERROR: {e}", file=sys.stderr)
            return 2
        except ConfigError as e:
            print(f"ERROR: {e}", file=sys.stderr)
            return 2
        except NotImplementedError:
            incomplete_sources.append(f"dataarts:{config.workspace_id}:not_implemented")
            execution.append(ExecutionMeta(operation="inspect_dataarts", incomplete=True))

    # MRS / CDM 巡检 — 后续扩展
    # TODO: from inspectors.mrs import inspect as inspect_mrs
    # TODO: from inspectors.cdm import inspect as inspect_cdm

    report = build_report(
        config, anomalies, execution, _requested_sources(config), incomplete_sources,
        extra_summary=extra_summary,
    )
    _emit(report, args.output)

    return 3 if not report["coverage"]["complete"] else 0


def _emit(report: dict, path: str | None) -> None:
    text = json.dumps(report, ensure_ascii=False, indent=2)
    if path:
        Path(path).write_text(text, encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    sys.exit(main())
