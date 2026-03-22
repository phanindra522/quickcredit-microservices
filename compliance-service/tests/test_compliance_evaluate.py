"""DLG cap (RBI 2026) and cooling-off."""

from datetime import date, timedelta

from fastapi.testclient import TestClient

from app.main import app
from app.service import _COOLING_OFF_DAYS, _DLG_CAP_PERCENT, evaluate_compliance


def test_dlg_exceeds_four_percent_fails():
    r = evaluate_compliance(100_000.0, 4.5, None)
    assert r.compliance_status.value == "FAIL"
    assert "4%" in r.reason or "4.0%" in r.reason
    assert "DLG" in r.reason


def test_dlg_at_cap_passes():
    r = evaluate_compliance(100_000.0, _DLG_CAP_PERCENT, None)
    assert r.compliance_status.value == "PASS"


def test_cooling_off_fails_within_window():
    prev = date(2026, 1, 1)
    ref = prev + timedelta(days=_COOLING_OFF_DAYS - 1)
    r = evaluate_compliance(50_000.0, 3.0, prev, reference_date=ref)
    assert r.compliance_status.value == "FAIL"
    assert "Cooling-off" in r.reason


def test_cooling_off_passes_after_window():
    prev = date(2026, 1, 1)
    ref = prev + timedelta(days=_COOLING_OFF_DAYS)
    r = evaluate_compliance(50_000.0, 3.0, prev, reference_date=ref)
    assert r.compliance_status.value == "PASS"


def test_post_evaluate_dlg_fail():
    c = TestClient(app)
    r = c.post(
        "/api/v1/compliance/evaluate",
        json={"loan_amount": 1.0, "fldg_percentage": 5.0},
    )
    assert r.status_code == 200
    assert r.json()["compliance_status"] == "FAIL"
