"""E3/E4 D-01 command-line entry point and state machine."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

from api.dataarts import input_output_tables as B10
from api.dataarts import job_instance_detail as B8
from api.obs import cat_object as B11
from common.config import Config, load_config
from common.credentials import Credentials, redact, resolve_credentials
from common.koocli import configure_cli_language
from common.obs_config import (
    ObsConfigError,
    ensure_obs_configuration,
    interactive_config_command,
    remediation_command,
)
from diagnosis import (
    classify_root_cause,
    engine_boundary,
    failed_nodes,
    log_excerpt,
    normalize_tables,
    recommended_actions,
)
from report import build_report, plan_document


class ObsReadBlocked(RuntimeError):
    """OBS authentication, authorization, or endpoint failure (exit 2)."""

    def __init__(self, kind: str, detail: str):
        self.kind = kind
        self.detail = detail
        super().__init__(detail)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="D-01 DataArts failed-job diagnosis")
    parser.add_argument("--config", required=True, help="diagnosis configuration JSON")
    parser.add_argument("--executor", default="koocli", choices=("koocli",))
    parser.add_argument("--profile", default=None, help="KooCLI profile name")
    parser.add_argument("--output", default=None, help="report output path; default stdout")
    parser.add_argument("--plan", action="store_true", help="print plan without cloud calls")
    return parser.parse_args(argv)


def diagnose(
    config: Config,
    credentials: Credentials | None,
    profile: str | None,
    *,
    redaction_credentials: Credentials | None = None,
) -> tuple[dict[str, Any], bool]:
    report_credentials = redaction_credentials or credentials
    limitations = [
        "LTS log not retrieved",
        "cross-service routing to D-04/D-06 not implemented",
    ]

    instance, instance_run = B8.call(config, credentials, profile)
    instance_ok = instance_run.ok and isinstance(instance, dict)
    if not instance_ok:
        limitations.append(
            f"DGC.ShowJobInstance failed: {instance_run.error or 'empty response'}"
        )

    nodes = failed_nodes(instance)
    node = nodes[0] if nodes else None
    if instance_ok and str(instance.get("status", "")).lower() != "fail":
        limitations.append("instance status is not fail")
    if not node:
        limitations.append("DGC.ShowJobInstance nodes contain no status=fail node")
    if len(nodes) > 1:
        limitations.append(
            f"multiple failed nodes found ({len(nodes)}); minimal demo diagnoses the first"
        )

    raw_log = ""
    log_run_ok = False
    if node:
        log_path = str(node.get("logPath") or node.get("log_path") or "")
        if not log_path:
            limitations.append("failed node has no logPath")
        else:
            raw_log, log_run = B11.call(log_path, report_credentials)
            log_run_ok = log_run.ok and bool(raw_log)
            if not log_run_ok:
                detail = log_run.error or "empty log body"
                if log_run.error_kind in {
                    B11.AUTHENTICATION,
                    B11.ACCESS_DENIED,
                    B11.ENDPOINT,
                }:
                    raise ObsReadBlocked(log_run.error_kind, detail)
                if log_run.error_kind == B11.OBJECT_NOT_FOUND:
                    safe_path = redact(log_path, report_credentials, limit=500)
                    limitations.append(
                        f"OBS log object not found for logPath: {safe_path}"
                    )
                elif log_run.error_kind == B11.NETWORK:
                    limitations.append(
                        "hcloud OBS cat network error: "
                        f"{detail}; check DNS/network connectivity; "
                        f"verify AK/SK with `{interactive_config_command()}`"
                    )
                elif log_run.error_kind == B11.EMPTY_BODY:
                    limitations.append("hcloud OBS cat returned an empty log body")
                else:
                    limitations.append(f"hcloud OBS cat failed: {detail}")

    tables, truncated, table_run = B10.call(config, credentials, profile)
    table_ok = table_run.ok and not truncated
    if not table_run.ok:
        limitations.append(
            f"DataArtsStudio.ListJobInputOutputTables failed: "
            f"{table_run.error or 'empty response'}"
        )
    if truncated:
        limitations.append("DataArtsStudio.ListJobInputOutputTables result truncated")

    affected, inputs, outputs = normalize_tables(tables)
    node_type = node.get("type", "") if node else ""
    boundary = engine_boundary(node_type)
    category = classify_root_cause(node_type, raw_log)
    excerpt = log_excerpt(raw_log, report_credentials) if raw_log else ""
    if log_run_ok and category == "unknown":
        limitations.append("root cause remained unknown after conservative classification")

    complete = (
        instance_ok
        and str(instance.get("status", "")).lower() == "fail"
        and node is not None
        and log_run_ok
        and table_ok
        and category != "unknown"
    )
    report = build_report(
        config,
        instance=instance,
        node=node,
        log_excerpt=excerpt,
        root_cause=category,
        boundary=boundary,
        affected_objects=affected,
        input_tables=inputs,
        output_tables=outputs,
        recommendations=recommended_actions(category),
        complete=complete,
        instance_evidence=instance_ok,
        log_evidence=log_run_ok,
        table_evidence=table_run.ok,
        limitations=limitations,
        credentials=report_credentials,
    )
    return report, complete


def _emit(document: dict[str, Any], output: str | None) -> None:
    text = json.dumps(document, ensure_ascii=False, indent=2)
    if output:
        Path(output).write_text(text + "\n", encoding="utf-8")
    else:
        print(text)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        config = load_config(args.config)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: config invalid: {redact(exc)}", file=sys.stderr)
        return 2

    if args.plan:
        _emit(plan_document(config), args.output)
        return 0

    try:
        configure_cli_language()
    except RuntimeError as exc:
        print(f"ERROR: {redact(exc)}", file=sys.stderr)
        return 2

    credentials, _source, channels = resolve_credentials(args.profile)
    if "koocli" not in channels:
        if args.profile:
            print(
                f"ERROR: KooCLI profile is unavailable: {args.profile}",
                file=sys.stderr,
            )
        else:
            print("ERROR: credentials not found (env AK/SK or --profile)", file=sys.stderr)
        return 2

    try:
        report_credentials = ensure_obs_configuration(
            config.region, credentials, args.profile
        )
    except ObsConfigError as exc:
        print(f"ERROR: {redact(exc, credentials)}", file=sys.stderr)
        print("Check the OBS endpoint/region and retry:", file=sys.stderr)
        print(f"  {remediation_command(config.region)}", file=sys.stderr)
        print("Verify OBS AK/SK interactively:", file=sys.stderr)
        print(f"  {interactive_config_command()}", file=sys.stderr)
        return 2

    try:
        report, complete = diagnose(
            config,
            credentials,
            args.profile,
            redaction_credentials=report_credentials,
        )
    except ObsReadBlocked as exc:
        if exc.kind == B11.ENDPOINT:
            print(
                f"ERROR: hcloud OBS cat endpoint/region error: {exc.detail}",
                file=sys.stderr,
            )
        else:
            print(
                f"ERROR: hcloud OBS cat authentication or access denied: {exc.detail}",
                file=sys.stderr,
            )
        print("Configure OBS and retry:", file=sys.stderr)
        print(f"  {remediation_command(config.region)}", file=sys.stderr)
        print("Verify OBS AK/SK interactively:", file=sys.stderr)
        print(f"  {interactive_config_command()}", file=sys.stderr)
        return 2
    _emit(report, args.output)
    return 0 if complete else 3


if __name__ == "__main__":
    sys.exit(main())
