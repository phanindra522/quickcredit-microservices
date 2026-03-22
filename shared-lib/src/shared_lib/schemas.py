"""Pydantic HTTP models shared across services."""

from __future__ import annotations

from datetime import date
from typing import Any, Optional

from pydantic import BaseModel, Field

# Single source of truth for risk API contract (health + assess responses).
# NTC: thin-file applicants may use verified utility bill data (RBI 2026).
RISK_SCORING_POLICY_ID = "ntc_utility_rbi2026_v1"


class IdentityCheckRequest(BaseModel):
    aadhaar_number: str
    pan_number: str
    video_kyc_status: str


class IdentityCheckResponse(BaseModel):
    status: str
    reason: str
    vault_verified: bool = False
    video_kyc_flag: Optional[str] = None


class RiskAssessRequest(BaseModel):
    cibil_score: Optional[int] = None
    monthly_income: float = Field(..., ge=0)
    utility_bill_verified: bool = False


class RiskAssessResponse(BaseModel):
    status: str
    composite_score: int
    risk_tier: str
    reason: str
    scoring_policy_id: str = Field(default=RISK_SCORING_POLICY_ID)


class ComplianceEvaluateRequest(BaseModel):
    loan_amount: float = Field(..., ge=0)
    fldg_percentage: float = Field(..., ge=0)
    previous_loan_date: Optional[date] = None
    reference_date: Optional[date] = None


class ComplianceEvaluateResponse(BaseModel):
    compliance_status: str
    reason: str


class LoanProcessRequest(BaseModel):
    aadhaar_number: str
    pan_number: str
    video_kyc_status: str
    cibil_score: Optional[int] = None
    monthly_income: float = Field(..., ge=0)
    utility_bill_verified: bool = Field(
        default=False,
        description="When True, allows NTC (thin bureau) using verified utility bill substitute.",
    )
    loan_amount: float = Field(..., ge=0)
    fldg_percentage: float = Field(..., ge=0)
    previous_loan_date: Optional[date] = None
    reference_date: Optional[date] = None


class LoanProcessResponse(BaseModel):
    approved: bool
    identity: Optional[dict[str, Any]] = None
    risk: Optional[dict[str, Any]] = None
    compliance: Optional[dict[str, Any]] = None
    transaction_log: dict[str, Any] = Field(default_factory=dict)
