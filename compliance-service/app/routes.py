"""HTTP routes for compliance service."""

from __future__ import annotations

from fastapi import APIRouter

from app.models import ComplianceEvaluateRequest, ComplianceEvaluateResponse
from app.service import evaluate_compliance

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "compliance"}


@router.post("/api/v1/compliance/evaluate", response_model=ComplianceEvaluateResponse)
def compliance_evaluate(body: ComplianceEvaluateRequest) -> ComplianceEvaluateResponse:
    r = evaluate_compliance(
        body.loan_amount,
        body.fldg_percentage,
        body.previous_loan_date,
        reference_date=body.reference_date,
    )
    return ComplianceEvaluateResponse(
        compliance_status=r.compliance_status.value,
        reason=r.reason,
    )
