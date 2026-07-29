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

    creds, source, channels = resolve_credentials(profile=args.profile)
    if creds is None or not creds.complete:
        if not channels:
            print("ERROR: credentials not found.", file=sys.stderr)
            print("方式一（环境变量）：设置任一 AK/SK 对", file=sys.stderr)
            print("  HUAWEICLOUD_SDK_AK/SK | HW_ACCESS_KEY/SECRET_KEY | HUAWEI_CLOUD_AK/SK | HWC_AK/SK | HUAWEI_AK/SK", file=sys.stderr)
            print("方式二（KooCLI profile）：", file=sys.stderr)
            print("  hcloud configure set \\", file=sys.stderr)
            print("    --cli-profile=myprofile \\", file=sys.stderr)
            print("    --cli-mode=AKSK \\", file=sys.stderr)
            print("    --cli-region=cn-east-3 \\", file=sys.stderr)
            print("    --cli-access-key=你的AK \\", file=sys.stderr)
            print("    --cli-secret-key=你的SK", file=sys.stderr)
            print(f"  配好后用 --profile myprofile 调用", file=sys.stderr)
            return 2
        print(f"OK: profile present, channels={sorted(channels)} (source={source})", file=sys.stderr)
        print("NOTE: env AK/SK 未配置，仅 KooCLI 通道可用；SDK/REST 通道不可用。", file=sys.stderr)
        return 0
    print(f"OK: credentials present (source={source}, channels={sorted(channels)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
