"""FLDG cap, cooling-off, compliance evaluation."""

from __future__ import annotations

from datetime import date, timedelta
from typing import Optional

from shared_lib.models import ComplianceResult, ComplianceStatus

_FLDG_CAP_PERCENT = 5.0
_COOLING_OFF_DAYS = 15


def evaluate_compliance(
    loan_amount: float,
    fldg_percentage: float,
    previous_loan_date: Optional[date],
    reference_date: Optional[date] = None,
) -> ComplianceResult:
    """RBI 2026 POC: FLDG cap and cooling-off."""
    _ = loan_amount
    if fldg_percentage > _FLDG_CAP_PERCENT:
        return ComplianceResult(
            compliance_status=ComplianceStatus.FAIL,
            reason=(
                f"FLDG {fldg_percentage}% exceeds RBI 2026 POC cap of {_FLDG_CAP_PERCENT}%"
            ),
        )

    today = reference_date or date.today()
    if previous_loan_date is not None:
        delta = today - previous_loan_date
        if delta.days < _COOLING_OFF_DAYS:
            return ComplianceResult(
                compliance_status=ComplianceStatus.FAIL,
                reason=(
                    f"Cooling-off: previous loan within {_COOLING_OFF_DAYS} days "
                    f"({delta.days} days ago)"
                ),
            )

    return ComplianceResult(
        compliance_status=ComplianceStatus.PASS,
        reason="FLDG and cooling-off checks passed",
    )


def cooling_off_window_end(previous_loan_date: date) -> date:
    return previous_loan_date + timedelta(days=_COOLING_OFF_DAYS)
