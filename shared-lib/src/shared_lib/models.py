"""Domain result types and loan context."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from enum import Enum
from typing import Any, Optional


class IdentityStatus(str, Enum):
    SUCCESS = "SUCCESS"
    IDENTITY_REJECTED = "IDENTITY_REJECTED"
    MANUAL_INTERVENTION_REQUIRED = "MANUAL_INTERVENTION_REQUIRED"


class RiskTier(str, Enum):
    LOW_RISK = "LOW_RISK"
    MEDIUM_RISK = "MEDIUM_RISK"
    HIGH_RISK = "HIGH_RISK"


class RiskStatus(str, Enum):
    SUCCESS = "SUCCESS"
    INVALID_INPUT = "INVALID_INPUT"
    REJECTED = "REJECTED"


class ComplianceStatus(str, Enum):
    PASS = "PASS"
    FAIL = "FAIL"


@dataclass
class IdentityResult:
    status: IdentityStatus
    reason: str
    vault_verified: bool = False
    video_kyc_flag: Optional[str] = None


@dataclass
class RiskResult:
    status: RiskStatus
    composite_score: int
    risk_tier: RiskTier
    reason: str


@dataclass
class ComplianceResult:
    compliance_status: ComplianceStatus
    reason: str


@dataclass
class LoanApplicationContext:
    aadhaar_number: str
    pan_number: str
    video_kyc_status: str
    cibil_score: Optional[int]
    monthly_income: float
    loan_amount: float
    fldg_percentage: float
    previous_loan_date: Optional[date]


@dataclass
class FinalDecision:
    approved: bool
    identity: Optional[IdentityResult] = None
    risk: Optional[RiskResult] = None
    compliance: Optional[ComplianceResult] = None
    transaction_log: dict[str, Any] = field(default_factory=dict)
