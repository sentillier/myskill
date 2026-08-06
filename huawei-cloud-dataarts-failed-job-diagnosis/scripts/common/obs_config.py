"""F2 OBS configuration and region gate."""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Any

from common.credentials import Credentials

PROFILE_TIMEOUT = 10
OBS_CONFIG_PATH = Path.home() / ".obsutilconfig"

_REGION_FIELDS = ("region", "cli-region", "regionId", "region_id")

_OBS_ENDPOINT_LINE = re.compile(
    r"^\s*endpoint\s*=\s*(?:https?://)?"
    r"obs\.([a-z0-9-]+)\.myhuaweicloud\.com/?\s*$",
    re.IGNORECASE,
)


class ObsConfigError(ValueError):
    """Local OBS/profile configuration error that must terminate with exit 2."""

    def __init__(self, fields: tuple[str, ...]):
        self.fields = tuple(dict.fromkeys(fields))
        super().__init__(
            "OBS configuration or region check failed"
            + (f" ({', '.join(self.fields)})" if self.fields else "")
        )


def remediation_command(region: str) -> str:
    return (
        "hcloud OBS config -i=你的AK -k=你的SK "
        f"-e=obs.{region}.myhuaweicloud.com"
    )


def interactive_config_command() -> str:
    return "hcloud obs config -interactive"


def _first(data: dict[str, Any], names: tuple[str, ...]) -> str:
    lowered = {str(key).lower(): value for key, value in data.items()}
    for name in names:
        value = lowered.get(name.lower())
        if value is not None and str(value).strip():
            return str(value).strip()
    return ""


def _profile_region(profile: str) -> str:
    try:
        result = subprocess.run(
            [
                "hcloud",
                "configure",
                "show",
                f"--cli-profile={profile}",
                "--cli-output=json",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=PROFILE_TIMEOUT,
            check=False,
        )
    except (subprocess.TimeoutExpired, OSError) as exc:
        raise ObsConfigError(("profile",)) from exc
    if result.returncode:
        raise ObsConfigError(("profile",))
    try:
        data = json.loads(result.stdout)
    except (json.JSONDecodeError, TypeError) as exc:
        raise ObsConfigError(("profile",)) from exc
    if not isinstance(data, dict):
        raise ObsConfigError(("profile",))

    region = _first(data, _REGION_FIELDS)
    if not region:
        raise ObsConfigError(("profile region",))
    return region.lower()


def _find_endpoint_line(path: Path) -> str:
    """Return the first ``endpoint=`` line of ``path`` (stripped), or ''.

    Reads the file with UTF-8 and ``replace`` error handling so a malformed
    byte never crashes the gate. Uses Python-native line iteration instead of
    shelling out to ``grep``, which is unavailable on Windows.
    """
    with path.open("r", encoding="utf-8", errors="replace") as stream:
        for line in stream:
            if line.lstrip().lower().startswith("endpoint"):
                return line.rstrip("\r\n")
    return ""


def _obs_region(path: Path) -> str:
    if not path.is_file():
        raise ObsConfigError(("OBS config",))
    endpoint_line = _find_endpoint_line(path)

    endpoint_match = _OBS_ENDPOINT_LINE.fullmatch(endpoint_line)
    if not endpoint_match:
        raise ObsConfigError(("region",))
    return endpoint_match.group(1).lower()


def ensure_obs_configuration(
    region: str,
    credentials: Credentials | None,
    profile: str | None,
    *,
    path: Path | None = None,
) -> Credentials | None:
    """Require the applicable profile/input/OBS endpoint regions to agree."""
    expected_region = region.strip().lower()
    if profile:
        profile_region = _profile_region(profile)
        if profile_region != expected_region:
            raise ObsConfigError(("region",))
        report_credentials = None
    elif credentials:
        profile_region = expected_region
        report_credentials = credentials
    else:
        raise ObsConfigError(("credentials",))

    obs_region = _obs_region(path or OBS_CONFIG_PATH)
    inconsistent = []
    if obs_region != profile_region:
        inconsistent.append("region")
    if inconsistent:
        raise ObsConfigError(tuple(inconsistent))
    return report_credentials
