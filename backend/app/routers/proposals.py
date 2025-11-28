from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from app.models import Proposal, ProposalCreate, ProposalProduct
from app.db import get_db
from app.auth import get_current_user
from datetime import datetime
import uuid

router = APIRouter()

@router.get("/", response_model=List[Proposal])
def list_proposals(
    accountId: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    owner: Optional[str] = Query(None),
    db=Depends(get_db),
    user=Depends(get_current_user),
):
    query = "MATCH (p:Proposal)"
    filters = []
    params = {}
    if status:
        filters.append("p.status = $status")
        params["status"] = status
    query += (" WHERE " + " AND ".join(filters)) if filters else ""
    query += " RETURN p ORDER BY p.createdAt DESC LIMIT 100"
    proposals = []
    for record in db.run(query, **params):
        p = record["p"]
        proposals.append(Proposal(
            proposalId=p["proposalId"],
            status=p["status"],
            createdAt=p["createdAt"],
            opportunityId=p.get("opportunityId", ""),
            products=p.get("products", []),
            complianceStatus=p.get("complianceStatus", None),
            terms=p.get("terms", None)
        ))
    return proposals

@router.post("/", response_model=Proposal)
def create_proposal(proposal: ProposalCreate, db=Depends(get_db), user=Depends(get_current_user)):
    proposal_id = str(uuid.uuid4())
    now = datetime.utcnow().isoformat()
    db.run(
        """
        CREATE (p:Proposal {
            proposalId: $proposalId, status: 'Draft', createdAt: datetime($createdAt),
            opportunityId: $opportunityId, products: $products, terms: $terms, complianceStatus: 'Pending'
        })
        """,
        proposalId=proposal_id, createdAt=now, opportunityId=proposal.opportunityId, products=[prod.dict() for prod in proposal.products], terms=proposal.terms
    )
    return Proposal(
        proposalId=proposal_id,
        status="Draft",
        createdAt=now,
        opportunityId=proposal.opportunityId,
        products=proposal.products,
        complianceStatus="Pending",
        terms=proposal.terms
    )

@router.get("/{proposalId}", response_model=Proposal)
def get_proposal(proposalId: str, db=Depends(get_db), user=Depends(get_current_user)):
    rec = db.run("MATCH (p:Proposal {proposalId: $proposalId}) RETURN p", proposalId=proposalId).single()
    if not rec:
        raise HTTPException(404, detail="Proposal not found")
    p = rec["p"]
    return Proposal(
        proposalId=p["proposalId"],
        status=p["status"],
        createdAt=p["createdAt"],
        opportunityId=p.get("opportunityId", ""),
        products=p.get("products", []),
        complianceStatus=p.get("complianceStatus", None),
        terms=p.get("terms", None)
    )

@router.patch("/{proposalId}", response_model=Proposal)
def update_proposal(proposalId: str, proposal: ProposalCreate, db=Depends(get_db), user=Depends(get_current_user)):
    rec = db.run("MATCH (p:Proposal {proposalId: $proposalId}) RETURN p", proposalId=proposalId).single()
    if not rec:
        raise HTTPException(404, detail="Proposal not found")
    db.run(
        """
        MATCH (p:Proposal {proposalId: $proposalId})
        SET p += {opportunityId: $opportunityId, products: $products, terms: $terms}
        RETURN p
        """,
        proposalId=proposalId, opportunityId=proposal.opportunityId, products=[prod.dict() for prod in proposal.products], terms=proposal.terms
    )
    p = db.run("MATCH (p:Proposal {proposalId: $proposalId}) RETURN p", proposalId=proposalId).single()["p"]
    return Proposal(
        proposalId=p["proposalId"],
        status=p["status"],
        createdAt=p["createdAt"],
        opportunityId=p.get("opportunityId", ""),
        products=p.get("products", []),
        complianceStatus=p.get("complianceStatus", None),
        terms=p.get("terms", None)
    )

@router.post("/{proposalId}/approve", response_model=Proposal)
def approve_proposal(proposalId: str, approverId: str, notes: Optional[str] = None, db=Depends(get_db), user=Depends(get_current_user)):
    rec = db.run("MATCH (p:Proposal {proposalId: $proposalId}) RETURN p", proposalId=proposalId).single()
    if not rec:
        raise HTTPException(404, detail="Proposal not found")
    db.run(
        "MATCH (p:Proposal {proposalId: $proposalId}) SET p.status = 'Approved', p.complianceStatus = 'Passed' RETURN p",
        proposalId=proposalId
    )
    p = db.run("MATCH (p:Proposal {proposalId: $proposalId}) RETURN p", proposalId=proposalId).single()["p"]
    return Proposal(
        proposalId=p["proposalId"],
        status=p["status"],
        createdAt=p["createdAt"],
        opportunityId=p.get("opportunityId", ""),
        products=p.get("products", []),
        complianceStatus=p.get("complianceStatus", None),
        terms=p.get("terms", None)
    )

@router.get("/{proposalId}/compliance")
def get_compliance_report(proposalId: str, db=Depends(get_db), user=Depends(get_current_user)):
    # Simulate compliance check
    rec = db.run("MATCH (p:Proposal {proposalId: $proposalId}) RETURN p", proposalId=proposalId).single()
    if not rec:
        raise HTTPException(404, detail="Proposal not found")
    # For demo, always pass
    return {"success": True, "data": {"status": "Passed", "issues": []}}
