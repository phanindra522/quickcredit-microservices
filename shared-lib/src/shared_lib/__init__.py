"""Shared types and HTTP schemas for QuickCredit."""

from shared_lib.models import (
    ComplianceResult,
    ComplianceStatus,
    FinalDecision,
    IdentityResult,
    IdentityStatus,
    LoanApplicationContext,
    RiskResult,
    RiskStatus,
    RiskTier,
)
from shared_lib.schemas import (
    RISK_SCORING_POLICY_ID,
    ComplianceEvaluateRequest,
    ComplianceEvaluateResponse,
    IdentityCheckRequest,
    IdentityCheckResponse,
    LoanProcessRequest,
    LoanProcessResponse,
    RiskAssessRequest,
    RiskAssessResponse,
)

__all__ = [
    "RISK_SCORING_POLICY_ID",
    "ComplianceEvaluateRequest",
    "ComplianceEvaluateResponse",
    "ComplianceResult",
    "ComplianceStatus",
    "FinalDecision",
    "IdentityCheckRequest",
    "IdentityCheckResponse",
    "IdentityResult",
    "IdentityStatus",
    "LoanApplicationContext",
    "LoanProcessRequest",
    "LoanProcessResponse",
    "RiskAssessRequest",
    "RiskAssessResponse",
    "RiskResult",
    "RiskStatus",
    "RiskTier",
]
