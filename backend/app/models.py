from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional
from datetime import datetime

class LeadBase(BaseModel):
    source: str
    accountId: str
    contact: dict
    data: Optional[dict] = None
    attachments: Optional[List[str]] = None

class LeadCreate(LeadBase):
    pass

class Lead(LeadBase):
    leadId: str
    status: str
    createdAt: datetime
    dataEntryError: bool

class ProposalProduct(BaseModel):
    productId: str
    quantity: int
    unitPrice: float

class ProposalBase(BaseModel):
    opportunityId: str
    products: List[ProposalProduct]
    terms: Optional[str] = None

class ProposalCreate(ProposalBase):
    pass

class Proposal(ProposalBase):
    proposalId: str
    status: str
    createdAt: datetime
    complianceStatus: Optional[str] = None

class ExceptionModel(BaseModel):
    exceptionId: str
    type: str
    description: str
    detectedAt: datetime
    status: str

class ComplianceIncident(BaseModel):
    incidentId: str
    description: str
    severity: str
    detectedAt: datetime
    status: str

class User(BaseModel):
    userId: str
    role: str
    accountId: str
    email: EmailStr
    enabled: bool
