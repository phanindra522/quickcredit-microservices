"""Orchestrate identity → risk → compliance over HTTP; build loan decision."""

from __future__ import annotations

import os

import httpx

from shared_lib.models import ComplianceStatus, IdentityStatus, RiskStatus
from shared_lib.schemas import ComplianceEvaluateRequest, LoanProcessRequest, LoanProcessResponse
from shared_lib.transaction import build_privacy_safe_transaction_log

IDENTITY_PATH = "/api/v1/identity/check"
RISK_PATH = "/api/v1/risk/assess"
COMPLIANCE_PATH = "/api/v1/compliance/evaluate"


def _urls() -> dict[str, str]:
    return {
        "identity": os.getenv("IDENTITY_SERVICE_URL", "http://127.0.0.1:8001").rstrip("/"),
        "risk": os.getenv("RISK_SERVICE_URL", "http://127.0.0.1:8002").rstrip("/"),
        "compliance": os.getenv("COMPLIANCE_SERVICE_URL", "http://127.0.0.1:8003").rstrip("/"),
    }


async def post_json(url: str, payload: dict) -> dict:
    async with httpx.AsyncClient(timeout=30.0) as client:
        r = await client.post(url, json=payload)
        r.raise_for_status()
        return r.json()


async def orchestrate_loan_process(body: LoanProcessRequest) -> LoanProcessResponse:
    u = _urls()
    identity_data = await post_json(
        f"{u['identity']}{IDENTITY_PATH}",
        {
            "aadhaar_number": body.aadhaar_number,
            "pan_number": body.pan_number,
            "video_kyc_status": body.video_kyc_status,
        },
    )
    if identity_data["status"] != IdentityStatus.SUCCESS.value:
        log = build_privacy_safe_transaction_log(
            identity_ok=False,
            risk_ok=False,
            compliance_ok=False,
            identity_reason=identity_data["reason"],
            risk_summary="not_run",
            compliance_reason="not_run",
        )
        return LoanProcessResponse(
            approved=False,
            identity=identity_data,
            risk=None,
            compliance=None,
            transaction_log=log,
        )

    risk_data = await post_json(
        f"{u['risk']}{RISK_PATH}",
        {
            "cibil_score": body.cibil_score,
            "monthly_income": body.monthly_income,
            "utility_bill_verified": body.utility_bill_verified,
        },
    )
    if risk_data["status"] != RiskStatus.SUCCESS.value:
        log = build_privacy_safe_transaction_log(
            identity_ok=True,
            risk_ok=False,
            compliance_ok=False,
            identity_reason=identity_data["reason"],
            risk_summary=risk_data["reason"],
            compliance_reason="not_run",
        )
        return LoanProcessResponse(
            approved=False,
            identity=identity_data,
            risk=risk_data,
            compliance=None,
            transaction_log=log,
        )

    comp = ComplianceEvaluateRequest(
        loan_amount=body.loan_amount,
        fldg_percentage=body.fldg_percentage,
        previous_loan_date=body.previous_loan_date,
        reference_date=body.reference_date,
    )
    compliance_data = await post_json(
        f"{u['compliance']}{COMPLIANCE_PATH}",
        comp.model_dump(mode="json"),
    )
    compliance_ok = compliance_data["compliance_status"] == ComplianceStatus.PASS.value
    approved = compliance_ok
    log = build_privacy_safe_transaction_log(
        identity_ok=True,
        risk_ok=True,
        compliance_ok=compliance_ok,
        identity_reason=identity_data["reason"],
        risk_summary=f"{risk_data['risk_tier']} score={risk_data['composite_score']}",
        compliance_reason=compliance_data["reason"],
    )
    return LoanProcessResponse(
        approved=approved,
        identity=identity_data,
        risk=risk_data,
        compliance=compliance_data,
        transaction_log=log,
    )
