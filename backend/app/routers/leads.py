from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional
from app.models import Lead, LeadCreate
from app.db import get_db
from app.auth import get_current_user
from datetime import datetime
import uuid

router = APIRouter()

@router.get("/", response_model=List[Lead])
def list_leads(
    status: Optional[str] = Query(None),
    accountId: Optional[str] = Query(None),
    createdAt: Optional[str] = Query(None),
    db=Depends(get_db),
    user=Depends(get_current_user),
):
    query = "MATCH (l:Lead)"
    filters = []
    params = {}
    if status:
        filters.append("l.status = $status")
        params["status"] = status
    if accountId:
        filters.append("l.accountId = $accountId")
        params["accountId"] = accountId
    if createdAt:
        filters.append("l.createdAt >= datetime($createdAt)")
        params["createdAt"] = createdAt
    if filters:
        query += " WHERE " + " AND ".join(filters)
    query += " RETURN l ORDER BY l.createdAt DESC LIMIT 100"
    leads = []
    for record in db.run(query, **params):
        l = record["l"]
        leads.append(Lead(
            leadId=l["leadId"],
            source=l["source"],
            status=l["status"],
            accountId=l["accountId"],
            createdAt=l["createdAt"],
            dataEntryError=l.get("dataEntryError", False),
            contact=l.get("contact", {}),
            data=l.get("data", {}),
            attachments=l.get("attachments", [])
        ))
    return leads

@router.post("/", response_model=Lead)
def create_lead(lead: LeadCreate, db=Depends(get_db), user=Depends(get_current_user)):
    # Validate email, dedupe
    email = lead.contact.get("email")
    if not email or "@" not in email:
        raise HTTPException(400, detail="Email required and must be valid")
    # Check duplicate
    dup = db.run("MATCH (l:Lead) WHERE l.contact.email = $email RETURN l LIMIT 1", email=email).single()
    if dup:
        raise HTTPException(400, detail="Duplicate lead for this email")
    lead_id = str(uuid.uuid4())
    now = datetime.utcnow().isoformat()
    db.run(
        """
        CREATE (l:Lead {
            leadId: $leadId, source: $source, accountId: $accountId, status: 'Pending',
            createdAt: datetime($createdAt), dataEntryError: false, contact: $contact, data: $data, attachments: $attachments
        })
        """,
        leadId=lead_id, source=lead.source, accountId=lead.accountId, createdAt=now,
        contact=lead.contact, data=lead.data or {}, attachments=lead.attachments or []
    )
    return Lead(
        leadId=lead_id,
        source=lead.source,
        status="Pending",
        accountId=lead.accountId,
        createdAt=now,
        dataEntryError=False,
        contact=lead.contact,
        data=lead.data or {},
        attachments=lead.attachments or []
    )

@router.get("/{leadId}", response_model=Lead)
def get_lead(leadId: str, db=Depends(get_db), user=Depends(get_current_user)):
    rec = db.run("MATCH (l:Lead {leadId: $leadId}) RETURN l", leadId=leadId).single()
    if not rec:
        raise HTTPException(404, detail="Lead not found")
    l = rec["l"]
    return Lead(
        leadId=l["leadId"],
        source=l["source"],
        status=l["status"],
        accountId=l["accountId"],
        createdAt=l["createdAt"],
        dataEntryError=l.get("dataEntryError", False),
        contact=l.get("contact", {}),
        data=l.get("data", {}),
        attachments=l.get("attachments", [])
    )

@router.patch("/{leadId}", response_model=Lead)
def update_lead(leadId: str, lead: LeadCreate, db=Depends(get_db), user=Depends(get_current_user)):
    rec = db.run("MATCH (l:Lead {leadId: $leadId}) RETURN l", leadId=leadId).single()
    if not rec:
        raise HTTPException(404, detail="Lead not found")
    db.run(
        """
        MATCH (l:Lead {leadId: $leadId})
        SET l += {source: $source, accountId: $accountId, contact: $contact, data: $data, attachments: $attachments}
        RETURN l
        """,
        leadId=leadId, source=lead.source, accountId=lead.accountId, contact=lead.contact, data=lead.data or {}, attachments=lead.attachments or []
    )
    l = db.run("MATCH (l:Lead {leadId: $leadId}) RETURN l", leadId=leadId).single()["l"]
    return Lead(
        leadId=l["leadId"],
        source=l["source"],
        status=l["status"],
        accountId=l["accountId"],
        createdAt=l["createdAt"],
        dataEntryError=l.get("dataEntryError", False),
        contact=l.get("contact", {}),
        data=l.get("data", {}),
        attachments=l.get("attachments", [])
    )

@router.post("/{leadId}/qualify", response_model=Lead)
def qualify_lead(leadId: str, overrideStatus: Optional[str] = None, reason: Optional[str] = None, db=Depends(get_db), user=Depends(get_current_user)):
    # Simulate agent qualification
    rec = db.run("MATCH (l:Lead {leadId: $leadId}) RETURN l", leadId=leadId).single()
    if not rec:
        raise HTTPException(404, detail="Lead not found")
    l = rec["l"]
    status = overrideStatus or "Qualified"
    db.run("MATCH (l:Lead {leadId: $leadId}) SET l.status = $status RETURN l", leadId=leadId, status=status)
    l = db.run("MATCH (l:Lead {leadId: $leadId}) RETURN l", leadId=leadId).single()["l"]
    return Lead(
        leadId=l["leadId"],
        source=l["source"],
        status=l["status"],
        accountId=l["accountId"],
        createdAt=l["createdAt"],
        dataEntryError=l.get("dataEntryError", False),
        contact=l.get("contact", {}),
        data=l.get("data", {}),
        attachments=l.get("attachments", [])
    )
