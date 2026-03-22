"""Smoke test: shared package imports."""

from shared_lib.models import IdentityStatus, RiskStatus
from shared_lib.schemas import LoanProcessRequest
from shared_lib.transaction import build_privacy_safe_transaction_log


def test_enums():
    assert IdentityStatus.SUCCESS.value == "SUCCESS"
    assert RiskStatus.REJECTED.value == "REJECTED"


def test_transaction_log():
    log = build_privacy_safe_transaction_log(
        identity_ok=True,
        risk_ok=True,
        compliance_ok=True,
        identity_reason="ok",
        risk_summary="ok",
        compliance_reason="ok",
    )
    assert log["biometric_data_stored"] is False


def test_loan_request():
    body = LoanProcessRequest(
        aadhaar_number="123456789012",
        pan_number="ABCDE1234F",
        video_kyc_status="COMPLETED",
        cibil_score=780,
        monthly_income=45000.0,
        loan_amount=150000.0,
        fldg_percentage=4.0,
    )
    assert body.cibil_score == 780
