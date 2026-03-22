"""HTTP routes for risk service."""

from __future__ import annotations

from fastapi import APIRouter

from app.models import RiskAssessRequest, RiskAssessResponse
from app.service import SCORING_POLICY_ID, assess_credit_risk

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "risk",
        "scoring_policy_id": SCORING_POLICY_ID,
    }


@router.post("/api/v1/risk/assess", response_model=RiskAssessResponse)
def risk_assess(body: RiskAssessRequest) -> RiskAssessResponse:
    r = assess_credit_risk(
        body.cibil_score,
        body.monthly_income,
        utility_bill_verified=body.utility_bill_verified,
    )
    return RiskAssessResponse(
        status=r.status.value,
        composite_score=r.composite_score,
        risk_tier=r.risk_tier.value,
        reason=r.reason,
        scoring_policy_id=SCORING_POLICY_ID,
    )
