import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def get_token(email, password):
    resp = client.post("/api/users/token", data={"email": email, "password": password})
    return resp.json()["access_token"]

def test_lead_lifecycle(monkeypatch):
    token = get_token("admin@example.com", "admin")
    headers = {"Authorization": f"Bearer {token}"}
    # Create lead
    lead = {
        "source": "webform",
        "accountId": "acct001",
        "contact": {"name": "Test User", "email": "test1@example.com"},
        "data": {"interest": "ProductX"},
        "attachments": []
    }
    resp = client.post("/api/leads/", json=lead, headers=headers)
    assert resp.status_code == 200
    lead_id = resp.json()["leadId"]
    # Get lead
    resp = client.get(f"/api/leads/{lead_id}", headers=headers)
    assert resp.status_code == 200
    # Qualify lead
    resp = client.post(f"/api/leads/{lead_id}/qualify", headers=headers)
    assert resp.status_code == 200
    assert resp.json()["status"] == "Qualified"
    # Duplicate email
    resp = client.post("/api/leads/", json=lead, headers=headers)
    assert resp.status_code == 400
