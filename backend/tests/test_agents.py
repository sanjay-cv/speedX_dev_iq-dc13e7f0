import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def get_token(email, password):
    resp = client.post("/api/users/token", data={"email": email, "password": password})
    return resp.json()["access_token"]

def test_agent_kill_switch():
    token = get_token("admin@example.com", "admin")
    headers = {"Authorization": f"Bearer {token}"}
    # Kill switch
    resp = client.post("/api/settings/kill-switch", headers=headers)
    assert resp.status_code == 200
    # Agent invoke should fail
    resp = client.post("/api/agents/invoke", json={"foo": "bar"}, headers=headers)
    assert resp.status_code == 503
    # Re-enable
    resp = client.post("/api/settings/enable-agents", headers=headers)
    assert resp.status_code == 200
    # Agent invoke should succeed
    resp = client.post("/api/agents/invoke", json={"foo": "bar"}, headers=headers)
    assert resp.status_code == 200
