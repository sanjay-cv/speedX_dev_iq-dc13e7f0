from fastapi import APIRouter, Depends, HTTPException
from app.auth import get_current_user, require_role
from typing import List

router = APIRouter()

AGENT_STATUS = {
    "LeadIntakeAgent": "active",
    "QualificationAgent": "idle",
    "CommunicationAgent": "active",
    "ProposalGenerationAgent": "idle",
    "ComplianceAgent": "active",
    "SupervisorAgent": "active"
}

@router.post("/invoke")
def invoke_agent_chain(payload: dict, user=Depends(get_current_user)):
    # Simulate kill switch
    from app.routers.settings import AGENTS_ENABLED
    if not AGENTS_ENABLED[0]:
        raise HTTPException(503, detail="Agents disabled by kill switch")
    # Simulate agent chain
    return {"success": True, "data": {"result": "Agent chain invoked", "input": payload}}

@router.get("/status")
def agent_status(user=Depends(get_current_user)):
    return {"success": True, "data": AGENT_STATUS}

@router.get("/logs")
def agent_logs(user=Depends(require_role("admin"))):
    # Simulate logs
    return {"success": True, "data": [
        {"timestamp": "2024-06-01T10:00:00Z", "agent": "LeadIntakeAgent", "action": "captured lead l123"},
        {"timestamp": "2024-06-01T10:01:00Z", "agent": "QualificationAgent", "action": "qualified lead l123"}
    ]}
