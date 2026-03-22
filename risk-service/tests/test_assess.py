"""CIBIL-only policy: null/0 → REJECTED; no utility/thin-file messaging."""

from fastapi.testclient import TestClient

from app.main import app
from app.service import SCORING_POLICY_ID, assess_credit_risk
from shared_lib.models import RiskStatus


def test_policy_id_constant():
    assert SCORING_POLICY_ID == "cibil_only_v2"


def test_assess_null_cibil_rejected():
    r = assess_credit_risk(None, 45_000.0)
    assert r.status == RiskStatus.REJECTED
    assert r.composite_score == 0
    assert "No CIBIL" in r.reason


def test_assess_zero_cibil_rejected():
    r = assess_credit_risk(0, 45_000.0)
    assert r.status == RiskStatus.REJECTED
    assert r.composite_score == 0


def test_post_assess_json_null_cibil_rejected():
    c = TestClient(app)
    resp = c.post(
        "/api/v1/risk/assess",
        json={"cibil_score": None, "monthly_income": 45000},
    )
    assert resp.headers.get("X-Scoring-Policy-Id") == "cibil_only_v2"
    assert resp.status_code == 200
    body = resp.json()
    assert body["status"] == "REJECTED"
    assert body["composite_score"] == 0
    assert body.get("scoring_policy_id") == "cibil_only_v2"
    assert "Thin-file" not in body["reason"]
    assert "utility" not in body["reason"].lower()


def test_post_assess_omitted_cibil_rejected():
    c = TestClient(app)
    resp = c.post(
        "/api/v1/risk/assess",
        json={"monthly_income": 45000},
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "REJECTED"
    assert data["composite_score"] == 0
    assert data.get("scoring_policy_id") == "cibil_only_v2"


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
    assert body.get("scoring_policy_id") == "cibil_only_v2"
