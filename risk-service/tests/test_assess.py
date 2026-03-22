"""NTC + utility bill (RBI 2026) and bureau-based risk policy."""

from fastapi.testclient import TestClient

from app.main import app
from app.service import SCORING_POLICY_ID, assess_credit_risk
from shared_lib.models import RiskStatus, RiskTier


def test_policy_id_constant():
    assert SCORING_POLICY_ID == "ntc_utility_rbi2026_v1"


def test_assess_null_cibil_rejected_without_utility():
    r = assess_credit_risk(None, 45_000.0, utility_bill_verified=False)
    assert r.status == RiskStatus.REJECTED
    assert r.composite_score == 0
    assert "utility" in r.reason.lower()


def test_assess_zero_cibil_rejected_without_utility():
    r = assess_credit_risk(0, 45_000.0, utility_bill_verified=False)
    assert r.status == RiskStatus.REJECTED
    assert r.composite_score == 0


def test_ntc_null_cibil_utility_verified_success():
    r = assess_credit_risk(None, 45_000.0, utility_bill_verified=True)
    assert r.status == RiskStatus.SUCCESS
    assert r.composite_score == 620
    assert r.risk_tier == RiskTier.MEDIUM_RISK
    assert "NTC" in r.reason
    assert "utility" in r.reason.lower()


def test_ntc_utility_income_band_high_risk():
    r = assess_credit_risk(None, 12_000.0, utility_bill_verified=True)
    assert r.status == RiskStatus.SUCCESS
    assert r.composite_score == 550
    assert r.risk_tier == RiskTier.HIGH_RISK


def test_post_assess_json_null_cibil_rejected_without_utility():
    c = TestClient(app)
    resp = c.post(
        "/api/v1/risk/assess",
        json={"cibil_score": None, "monthly_income": 45000},
    )
    assert resp.headers.get("X-Scoring-Policy-Id") == "ntc_utility_rbi2026_v1"
    assert resp.status_code == 200
    body = resp.json()
    assert body["status"] == "REJECTED"
    assert body["composite_score"] == 0
    assert body.get("scoring_policy_id") == "ntc_utility_rbi2026_v1"


def test_post_assess_ntc_utility_success():
    c = TestClient(app)
    resp = c.post(
        "/api/v1/risk/assess",
        json={
            "cibil_score": None,
            "monthly_income": 45000,
            "utility_bill_verified": True,
        },
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["status"] == "SUCCESS"
    assert body["composite_score"] == 620
    assert body.get("scoring_policy_id") == "ntc_utility_rbi2026_v1"


def test_post_assess_omitted_cibil_rejected_without_utility():
    c = TestClient(app)
    resp = c.post(
        "/api/v1/risk/assess",
        json={"monthly_income": 45000},
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "REJECTED"
    assert data["composite_score"] == 0
    assert data.get("scoring_policy_id") == "ntc_utility_rbi2026_v1"


def test_post_assess_cibil_420_is_success_not_null_case():
    """Composite 420 with SUCCESS means numeric score 420 was sent — not null."""
    c = TestClient(app)
    resp = c.post(
        "/api/v1/risk/assess",
        json={"cibil_score": 420, "monthly_income": 45000},
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["status"] == "SUCCESS"
    assert body["composite_score"] == 420
    assert body.get("scoring_policy_id") == "ntc_utility_rbi2026_v1"
