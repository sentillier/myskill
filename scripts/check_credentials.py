"""F1 凭证 fail-fast 门。

第一个运行时检查，缺失即 exit 2。
支持 --profile 走 KooCLI profile 凭证（G3 统一入口）。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common.credentials import resolve_credentials


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="credential fail-fast gate")
    p.add_argument("--profile", default=None, help="KooCLI profile name (default: env vars)")
    args = p.parse_args(argv)

    creds, source = resolve_credentials(profile=args.profile)
    if creds is None or not creds.complete:
        print("ERROR: credentials not found.", file=sys.stderr)
        print("Set one of the AK/SK env pairs:", file=sys.stderr)
        print("  HUAWEICLOUD_SDK_AK/SK | HW_ACCESS_KEY/SECRET_KEY | HUAWEI_CLOUD_AK/SK | HWC_AK/SK | HUAWEI_AK/SK", file=sys.stderr)
        if args.profile:
            print(f"Or configure KooCLI profile '{args.profile}' via: hcloud configure set --cli-profile={args.profile}", file=sys.stderr)
        return 2
    print(f"OK: credentials present (source={source})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
