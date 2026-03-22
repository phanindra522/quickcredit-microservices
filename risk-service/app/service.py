"""CIBIL-only credit risk scoring."""

from __future__ import annotations

from typing import Optional

from shared_lib.models import RiskResult, RiskStatus, RiskTier
from shared_lib.schemas import RISK_SCORING_POLICY_ID as SCORING_POLICY_ID


def assess_credit_risk(cibil_score: Optional[int], monthly_income: float) -> RiskResult:
    """Composite score and tier from CIBIL; null/0 declined."""
    _ = monthly_income

    if cibil_score is not None and not (0 <= cibil_score <= 900):
        return RiskResult(
            status=RiskStatus.INVALID_INPUT,
            composite_score=0,
            risk_tier=RiskTier.HIGH_RISK,
            reason="CIBIL score out of valid range",
        )

    if cibil_score is None:
        return RiskResult(
            status=RiskStatus.REJECTED,
            composite_score=0,
            risk_tier=RiskTier.HIGH_RISK,
            reason="No CIBIL score provided; declined",
        )

    if cibil_score == 0:
        return RiskResult(
            status=RiskStatus.REJECTED,
            composite_score=0,
            risk_tier=RiskTier.HIGH_RISK,
            reason="CIBIL score is zero; declined",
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
