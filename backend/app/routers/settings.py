from fastapi import APIRouter, Depends, HTTPException
from app.auth import require_role

router = APIRouter()

AGENTS_ENABLED = [True]  # Mutable for kill switch

@router.post("/kill-switch")
def kill_switch(user=Depends(require_role("admin"))):
    AGENTS_ENABLED[0] = False
    return {"success": True, "data": "All agents disabled"}

@router.post("/enable-agents")
def enable_agents(user=Depends(require_role("admin"))):
    AGENTS_ENABLED[0] = True
    return {"success": True, "data": "Agents enabled"}
