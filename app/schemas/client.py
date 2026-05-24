from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class ClientCreate(BaseModel):
    cliente_nome: str
    cliente_email: EmailStr
    tipo_solicitacao: str
    valor_patrimonio: float

class WebhookPayload(BaseModel):
    event_id: str
    card_id: str
    cliente_email: EmailStr
    timestamp: datetime

class ClientResponse(BaseModel):
    id: int
    nome: str
    email: str
    status: str
    prioridade: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True