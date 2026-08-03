"""F2 OBS configuration consistency gate."""
from __future__ import annotations

import hmac
import json
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from common.credentials import Credentials

PROFILE_TIMEOUT = 10
GREP_TIMEOUT = 10
OBS_CONFIG_PATH = Path.home() / ".obsutilconfig"

_AK_FIELDS = ("access-key", "accessKeyId", "access_key", "accesskey", "ak")
_SK_FIELDS = ("secret-key", "secretAccessKey", "secret_key", "secretkey", "sk")
_REGION_FIELDS = ("region", "cli-region", "regionId", "region_id")

_MASKED_AK = re.compile(r"^([^*]{3})\*+([^*]{3})$")
_OBS_AK_LINE = re.compile(r"^\s*ak\s*=\s*(\S{6,})\s*$", re.IGNORECASE)
_OBS_ENDPOINT_LINE = re.compile(
    r"^\s*endpoint\s*=\s*(?:https?://)?"
    r"obs\.([a-z0-9-]+)\.myhuaweicloud\.com/?\s*$",
    re.IGNORECASE,
)
_GREP_AK_PATTERN = (
    r"^[[:space:]]*ak[[:space:]]*=[[:space:]]*"
    r"[^[:space:]]{6,}[[:space:]]*$"
)
_GREP_ENDPOINT_PATTERN = (
    r"^[[:space:]]*endpoint[[:space:]]*=[[:space:]]*"
    r"(https?://)?obs\.[a-z0-9-]+\.myhuaweicloud\.com/?"
    r"[[:space:]]*$"
)


@dataclass(frozen=True)
class CredentialFingerprint:
    prefix: str
    suffix: str

    def matches(self, other: "CredentialFingerprint") -> bool:
        return hmac.compare_digest(
            f"{self.prefix}\0{self.suffix}",
            f"{other.prefix}\0{other.suffix}",
        )


class ObsConfigError(ValueError):
    """Local OBS/profile configuration error that must terminate with exit 2."""

    def __init__(self, fields: tuple[str, ...]):
        self.fields = tuple(dict.fromkeys(fields))
        super().__init__(
            "OBS configuration cannot be proven consistent"
            + (f" ({', '.join(self.fields)})" if self.fields else "")
        )


def remediation_command(region: str) -> str:
    return (
        "hcloud OBS config -i=你的AK -k=你的SK "
        f"-e=obs.{region}.myhuaweicloud.com"
    )


def _first(data: dict[str, Any], names: tuple[str, ...]) -> str:
    lowered = {str(key).lower(): value for key, value in data.items()}
    for name in names:
        value = lowered.get(name.lower())
        if value is not None and str(value).strip():
            return str(value).strip()
    return ""


def _masked_fingerprint(value: str) -> CredentialFingerprint | None:
    match = _MASKED_AK.fullmatch(value)
    if not match:
        return None
    return CredentialFingerprint(match.group(1), match.group(2))


def _plain_fingerprint(value: str) -> CredentialFingerprint | None:
    if len(value) < 6:
        return None
    return CredentialFingerprint(value[:3], value[-3:])


def _profile_identity(profile: str) -> tuple[CredentialFingerprint, str]:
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

    fingerprint = _masked_fingerprint(_first(data, _AK_FIELDS))
    sk = _first(data, _SK_FIELDS)
    region = _first(data, _REGION_FIELDS)
    invalid = []
    if fingerprint is None:
        invalid.append("AK fingerprint")
    if not sk:
        invalid.append("profile SK")
    if not region:
        invalid.append("region")
    if invalid:
        raise ObsConfigError(tuple(invalid))
    return fingerprint, region


def _grep_line(path: Path, pattern: str, field: str) -> str:
    try:
        result = subprocess.run(
            ["grep", "-E", "-i", "-m", "1", pattern, str(path)],
            capture_output=True,
            text=True,
            timeout=GREP_TIMEOUT,
            check=False,
        )
    except (subprocess.TimeoutExpired, OSError) as exc:
        raise ObsConfigError((field,)) from exc
    if result.returncode:
        raise ObsConfigError((field,))
    return result.stdout.strip()


def _obs_identity(path: Path) -> tuple[CredentialFingerprint, str]:
    ak_line = _grep_line(path, _GREP_AK_PATTERN, "AK fingerprint")
    endpoint_line = _grep_line(path, _GREP_ENDPOINT_PATTERN, "region")

    ak_match = _OBS_AK_LINE.fullmatch(ak_line)
    endpoint_match = _OBS_ENDPOINT_LINE.fullmatch(endpoint_line)
    if not ak_match:
        raise ObsConfigError(("AK fingerprint",))
    fingerprint = _plain_fingerprint(ak_match.group(1))
    if fingerprint is None:
        raise ObsConfigError(("AK fingerprint",))
    if not endpoint_match:
        raise ObsConfigError(("region",))
    return fingerprint, endpoint_match.group(1).lower()


def ensure_obs_configuration(
    region: str,
    credentials: Credentials | None,
    profile: str | None,
    *,
    path: Path | None = None,
) -> Credentials | None:
    """Require DataArts and OBS to share an AK fingerprint and region."""
    if profile:
        active_fingerprint, profile_region = _profile_identity(profile)
        if profile_region != region:
            raise ObsConfigError(("region",))
        report_credentials = None
    elif credentials:
        active_fingerprint = _plain_fingerprint(credentials.ak)
        if active_fingerprint is None:
            raise ObsConfigError(("AK fingerprint",))
        profile_region = region
        report_credentials = credentials
    else:
        raise ObsConfigError(("AK fingerprint",))

    obs_fingerprint, obs_region = _obs_identity(path or OBS_CONFIG_PATH)
    inconsistent = []
    if not active_fingerprint.matches(obs_fingerprint):
        inconsistent.append("AK fingerprint")
    if obs_region != profile_region:
        inconsistent.append("region")
    if inconsistent:
        raise ObsConfigError(tuple(inconsistent))
    return report_credentials
