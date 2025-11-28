import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def get_token(email, password):
    resp = client.post("/api/users/token", data={"email": email, "password": password})
    return resp.json()["access_token"]

def test_proposal_lifecycle():
    token = get_token("admin@example.com", "admin")
    headers = {"Authorization": f"Bearer {token}"}
    # Create proposal
    proposal = {
        "opportunityId": "opp001",
        "products": [{"productId": "prod1", "quantity": 2, "unitPrice": 1000.0}],
        "terms": "Standard terms"
    }
    resp = client.post("/api/proposals/", json=proposal, headers=headers)
    assert resp.status_code == 200
    proposal_id = resp.json()["proposalId"]
    # Get proposal
    resp = client.get(f"/api/proposals/{proposal_id}", headers=headers)
    assert resp.status_code == 200
    # Approve proposal
    resp = client.post(f"/api/proposals/{proposal_id}/approve?approverId=u1", headers=headers)
    assert resp.status_code == 200
    assert resp.json()["status"] == "Approved"
    # Compliance check
    resp = client.get(f"/api/proposals/{proposal_id}/compliance", headers=headers)
    assert resp.status_code == 200
    assert resp.json()["data"]["status"] == "Passed"
