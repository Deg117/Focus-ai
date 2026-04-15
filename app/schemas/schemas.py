from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from app.models.models import DistractionType


# ---------------------------------------------------------------------------
# Eventos de distracción (WebSocket payload)
# ---------------------------------------------------------------------------

class DistractionEventIn(BaseModel):
    """Payload que envía el frontend por WebSocket."""
    type: DistractionType
    timestamp: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}\|\d{2}:\d{2}:\d{2}$",
                           description="Formato: 2026-04-12|14:35:22")
    duration_seconds: float = Field(..., ge=0)


class DistractionEventOut(BaseModel):
    id: int
    session_id: str
    type: DistractionType
    timestamp: str
    duration_seconds: float

    model_config = {"from_attributes": True}


# ---------------------------------------------------------------------------
# Sesiones
# ---------------------------------------------------------------------------

class SessionCreate(BaseModel):
    pass  # El user_id viene del token JWT


class SessionOut(BaseModel):
    id: str
    started_at: datetime
    ended_at: Optional[datetime] = None
    synced: bool
    event_count: int = 0

    model_config = {"from_attributes": True}


# ---------------------------------------------------------------------------
# WebSocket messages
# ---------------------------------------------------------------------------

class WSMessage(BaseModel):
    """Mensajes que el servidor envía al cliente por WebSocket."""
    action: str          # "event_saved" | "alert" | "session_ended"
    payload: dict = {}


class WSAlert(BaseModel):
    """Alerta enviada al frontend para mostrar el toast."""
    type: DistractionType
    message: str
    event_id: int
