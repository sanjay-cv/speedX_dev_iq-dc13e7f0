from fastapi import APIRouter, Depends, HTTPException
from typing import List, Optional
from app.models import ExceptionModel, ComplianceIncident
from app.db import get_db
from app.auth import get_current_user
from datetime import datetime
import uuid

router = APIRouter()

@router.get("/exceptions", response_model=List[ExceptionModel])
def list_exceptions(db=Depends(get_db), user=Depends(get_current_user)):
    query = "MATCH (e:Exception) RETURN e ORDER BY e.detectedAt DESC LIMIT 100"
    exceptions = []
    for record in db.run(query):
        e = record["e"]
        exceptions.append(ExceptionModel(
            exceptionId=e["exceptionId"],
            type=e["type"],
            description=e["description"],
            detectedAt=e["detectedAt"],
            status=e.get("status", "open")
        ))
    return exceptions

@router.post("/exceptions", response_model=ExceptionModel)
def log_exception(exc: ExceptionModel, db=Depends(get_db), user=Depends(get_current_user)):
    db.run(
        """
        CREATE (e:Exception {
            exceptionId: $exceptionId, type: $type, description: $description, detectedAt: datetime($detectedAt), status: $status
        })
        """,
        exceptionId=exc.exceptionId or str(uuid.uuid4()),
        type=exc.type,
        description=exc.description,
        detectedAt=exc.detectedAt.isoformat() if isinstance(exc.detectedAt, datetime) else exc.detectedAt,
        status=exc.status or "open"
    )
    return exc

@router.patch("/exceptions/{exceptionId}", response_model=ExceptionModel)
def update_exception(exceptionId: str, status: str, db=Depends(get_db), user=Depends(get_current_user)):
    rec = db.run("MATCH (e:Exception {exceptionId: $exceptionId}) RETURN e", exceptionId=exceptionId).single()
    if not rec:
        raise HTTPException(404, detail="Exception not found")
    db.run(
        "MATCH (e:Exception {exceptionId: $exceptionId}) SET e.status = $status RETURN e",
        exceptionId=exceptionId, status=status
    )
    e = db.run("MATCH (e:Exception {exceptionId: $exceptionId}) RETURN e", exceptionId=exceptionId).single()["e"]
    return ExceptionModel(
        exceptionId=e["exceptionId"],
        type=e["type"],
        description=e["description"],
        detectedAt=e["detectedAt"],
        status=e.get("status", "open")
    )

@router.get("/compliance-incidents", response_model=List[ComplianceIncident])
def list_compliance_incidents(db=Depends(get_db), user=Depends(get_current_user)):
    query = "MATCH (c:ComplianceIncident) RETURN c ORDER BY c.detectedAt DESC LIMIT 100"
    incidents = []
    for record in db.run(query):
        c = record["c"]
        incidents.append(ComplianceIncident(
            incidentId=c["incidentId"],
            description=c["description"],
            severity=c["severity"],
            detectedAt=c["detectedAt"],
            status=c.get("status", "open")
        ))
    return incidents

@router.patch("/compliance-incidents/{incidentId}", response_model=ComplianceIncident)
def update_compliance_incident(incidentId: str, status: str, db=Depends(get_db), user=Depends(get_current_user)):
    rec = db.run("MATCH (c:ComplianceIncident {incidentId: $incidentId}) RETURN c", incidentId=incidentId).single()
    if not rec:
        raise HTTPException(404, detail="Incident not found")
    db.run(
        "MATCH (c:ComplianceIncident {incidentId: $incidentId}) SET c.status = $status RETURN c",
        incidentId=incidentId, status=status
    )
    c = db.run("MATCH (c:ComplianceIncident {incidentId: $incidentId}) RETURN c", incidentId=incidentId).single()["c"]
    return ComplianceIncident(
        incidentId=c["incidentId"],
        description=c["description"],
        severity=c["severity"],
        detectedAt=c["detectedAt"],
        status=c.get("status", "open")
    )
