"""RBAC: persona LCM requires LCM or ADMIN; persona RN requires RN or ADMIN; else 403."""
import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

SUMMARY_URL = "/v1/patients/patient-123/summary"
VALID_BODY = {
    "persona": "LCM",
    "inputs": {
        "ehr_referrals_text": "ref",
        "clinical_notes_labs_text": "notes",
        "care_plans_updates_text": "plans",
    },
    "options": {"include_citations": False, "max_length": "medium"},
}


def test_lcm_persona_allows_lcm_role():
    response = client.post(
        SUMMARY_URL,
        json=VALID_BODY,
        headers={"X-User-Role": "LCM"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["meta"]["persona"] == "LCM"
    assert data["summary"]["priority_level"] in ("low", "medium", "high", "critical")


def test_lcm_persona_allows_admin_role():
    response = client.post(
        SUMMARY_URL,
        json=VALID_BODY,
        headers={"X-User-Role": "ADMIN"},
    )
    assert response.status_code == 200


def test_lcm_persona_rejects_rn_role():
    response = client.post(
        SUMMARY_URL,
        json={**VALID_BODY, "persona": "LCM"},
        headers={"X-User-Role": "RN"},
    )
    assert response.status_code == 403


def test_rn_persona_allows_rn_role():
    body = {**VALID_BODY, "persona": "RN"}
    response = client.post(
        SUMMARY_URL,
        json=body,
        headers={"X-User-Role": "RN"},
    )
    assert response.status_code == 200
    assert response.json()["meta"]["persona"] == "RN"


def test_rn_persona_rejects_lcm_role():
    response = client.post(
        SUMMARY_URL,
        json={**VALID_BODY, "persona": "RN"},
        headers={"X-User-Role": "LCM"},
    )
    assert response.status_code == 403


def test_missing_role_returns_403():
    response = client.post(SUMMARY_URL, json=VALID_BODY)
    assert response.status_code == 403
