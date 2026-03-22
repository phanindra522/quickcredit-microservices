"""Privacy-safe transaction log payload (no biometrics / raw KYC storage)."""

from __future__ import annotations

from typing import Any


def build_privacy_safe_transaction_log(
    *,
    identity_ok: bool,
    risk_ok: bool,
    compliance_ok: bool,
    identity_reason: str,
    risk_summary: str,
    compliance_reason: str,
) -> dict[str, Any]:
    return {
        "identity_verification_flag": identity_ok,
        "risk_assessment_flag": risk_ok,
        "compliance_flag": compliance_ok,
        "identity_reason": identity_reason,
        "risk_summary": risk_summary,
        "compliance_reason": compliance_reason,
        "biometric_data_stored": False,
    }
