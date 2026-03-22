"""Credit risk: CIBIL bureau scoring or NTC path via verified utility bill (RBI 2026)."""

from __future__ import annotations

from typing import Optional

from shared_lib.models import RiskResult, RiskStatus, RiskTier
from shared_lib.schemas import RISK_SCORING_POLICY_ID as SCORING_POLICY_ID


def _ntc_utility_based_result(monthly_income: float) -> RiskResult:
    """Thin-file / no bureau: substitute score from income + verified utility bill."""
    if monthly_income >= 25_000:
        composite = 620
        tier = RiskTier.MEDIUM_RISK
    elif monthly_income >= 15_000:
        composite = 580
        tier = RiskTier.MEDIUM_RISK
    else:
        composite = 550
        tier = RiskTier.HIGH_RISK
    return RiskResult(
        status=RiskStatus.SUCCESS,
        composite_score=composite,
        risk_tier=tier,
        reason=(
            "NTC: no bureau history; utility bill verified — RBI 2026 thin-file substitute"
        ),
    )


def assess_credit_risk(
    cibil_score: Optional[int],
    monthly_income: float,
    *,
    utility_bill_verified: bool = False,
) -> RiskResult:
    """Composite score from CIBIL, or NTC path when bureau is absent and utility is verified."""
    if cibil_score is not None and not (0 <= cibil_score <= 900):
        return RiskResult(
            status=RiskStatus.INVALID_INPUT,
            composite_score=0,
            risk_tier=RiskTier.HIGH_RISK,
            reason="CIBIL score out of valid range",
        )

    thin_file = cibil_score is None or cibil_score == 0
    if thin_file:
        if utility_bill_verified:
            return _ntc_utility_based_result(monthly_income)
        if cibil_score is None:
            return RiskResult(
                status=RiskStatus.REJECTED,
                composite_score=0,
                risk_tier=RiskTier.HIGH_RISK,
                reason="No CIBIL score; NTC requires verified utility bill data",
            )
        return RiskResult(
            status=RiskStatus.REJECTED,
            composite_score=0,
            risk_tier=RiskTier.HIGH_RISK,
            reason="CIBIL score is zero; NTC requires verified utility bill data",
        )

    if cibil_score > 750:
        composite = max(min(cibil_score, 900), 751)
        return RiskResult(
            status=RiskStatus.SUCCESS,
            composite_score=composite,
            risk_tier=RiskTier.LOW_RISK,
            reason="CIBIL above 750: LOW_RISK per legacy policy",
        )

    composite = cibil_score
    tier = RiskTier.MEDIUM_RISK if composite >= 600 else RiskTier.HIGH_RISK
    return RiskResult(
        status=RiskStatus.SUCCESS,
        composite_score=int(composite),
        risk_tier=tier,
        reason="Standard bureau-based tier for non-prime applicant",
    )
