"""KYC validation: PAN, Aadhaar, simulated vault, video KYC."""

from __future__ import annotations

import re
import time
from typing import Optional

from shared_lib.models import IdentityResult, IdentityStatus

_PAN_PATTERN = re.compile(r"^[A-Z]{5}[0-9]{4}[A-Z]$")
_AADHAAR_PATTERN = re.compile(r"^\d{12}$")


def validate_pan_format(pan_number: str) -> bool:
    """Validate PAN structure (ABCDE1234F style)."""
    normalized = (pan_number or "").strip().upper()
    return bool(_PAN_PATTERN.fullmatch(normalized))


def validate_aadhaar_format(aadhaar_number: str) -> bool:
    """Validate Aadhaar as exactly 12 digits."""
    digits = (aadhaar_number or "").strip().replace(" ", "")
    return bool(_AADHAAR_PATTERN.fullmatch(digits))


def simulate_uidai_nsdl_vault_lookup(aadhaar_number: str, pan_number: str) -> bool:
    """Simulated vault call (no network)."""
    _ = (aadhaar_number, pan_number)
    time.sleep(0)
    return True


def run_identity_check(
    aadhaar_number: str,
    pan_number: str,
    video_kyc_status: str,
) -> IdentityResult:
    """Run KYC pipeline: format checks, vault sim, video KYC gating."""
    if not validate_pan_format(pan_number):
        return IdentityResult(
            status=IdentityStatus.IDENTITY_REJECTED,
            reason="PAN malformed or invalid format",
            vault_verified=False,
        )
    if not validate_aadhaar_format(aadhaar_number):
        return IdentityResult(
            status=IdentityStatus.IDENTITY_REJECTED,
            reason="Aadhaar must be exactly 12 digits",
            vault_verified=False,
        )

    pan_norm = pan_number.strip().upper()
    aadhaar_digits = aadhaar_number.strip().replace(" ", "")
    if not simulate_uidai_nsdl_vault_lookup(aadhaar_digits, pan_norm):
        return IdentityResult(
            status=IdentityStatus.IDENTITY_REJECTED,
            reason="Vault verification failed",
            vault_verified=False,
        )

    vks = (video_kyc_status or "").strip().upper()
    if vks != "COMPLETED":
        return IdentityResult(
            status=IdentityStatus.MANUAL_INTERVENTION_REQUIRED,
            reason="Video KYC not completed; manual intervention required",
            vault_verified=True,
            video_kyc_flag="PENDING_REVIEW",
        )

    return IdentityResult(
        status=IdentityStatus.SUCCESS,
        reason="Identity verified",
        vault_verified=True,
        video_kyc_flag="COMPLETED",
    )


def format_aadhaar_for_external_call(aadhaar_number: str) -> Optional[str]:
    """Normalize Aadhaar digits for external API (no biometric storage)."""
    digits = (aadhaar_number or "").strip().replace(" ", "")
    if not _AADHAAR_PATTERN.fullmatch(digits):
        return None
    return digits
