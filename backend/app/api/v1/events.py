from datetime import datetime
from typing import Any

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.db.models import Event
from app.db.session import get_db

router = APIRouter()


class EventInput(BaseModel):
    correlation_id: str = Field(min_length=1)
    event_type: str = Field(min_length=1)
    source: str | None = None
    payload: dict[str, Any] = Field(default_factory=dict)


@router.post("", status_code=201)
def ingest_event(item: EventInput, db: Session = Depends(get_db)):
    event = Event(**item.model_dump())
    db.add(event)
    db.commit()
    db.refresh(event)
    return {"id": event.id, "correlation_id": event.correlation_id, "event_type": event.event_type}


@router.get("")
def list_events(correlation_id: str | None = None, limit: int = 100, db: Session = Depends(get_db)):
    query = db.query(Event)
    if correlation_id:
        query = query.filter(Event.correlation_id == correlation_id)
    events = query.order_by(Event.created_at.desc()).limit(min(limit, 500)).all()
    return [
        {
            "id": event.id,
            "correlation_id": event.correlation_id,
            "event_type": event.event_type,
            "source": event.source,
            "payload": event.payload,
            "created_at": event.created_at.isoformat(),
        }
        for event in events
    ]
