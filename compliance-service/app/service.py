"""DLG (portfolio guarantee) cap, cooling-off, RBI 2026 compliance evaluation."""

from __future__ import annotations

from datetime import date, timedelta
from typing import Optional

from shared_lib.models import ComplianceResult, ComplianceStatus

# RBI 2026: DLG / guarantee must not exceed 4% of portfolio (POC uses single-deal %).
_DLG_CAP_PERCENT = 4.0
_COOLING_OFF_DAYS = 15


def evaluate_compliance(
    loan_amount: float,
    fldg_percentage: float,
    previous_loan_date: Optional[date],
    reference_date: Optional[date] = None,
) -> ComplianceResult:
    """RBI 2026: DLG cap and cooling-off."""
    _ = loan_amount
    if fldg_percentage > _DLG_CAP_PERCENT:
        return ComplianceResult(
            compliance_status=ComplianceStatus.FAIL,
            reason=(
                f"DLG {fldg_percentage}% exceeds RBI 2026 limit of {_DLG_CAP_PERCENT}% "
                "of portfolio"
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
        reason="DLG and cooling-off checks passed (RBI 2026)",
    )


def cooling_off_window_end(previous_loan_date: date) -> date:
    return previous_loan_date + timedelta(days=_COOLING_OFF_DAYS)
