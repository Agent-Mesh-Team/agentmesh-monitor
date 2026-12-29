from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.models import CostRecord, Event, Evaluation
from app.db.session import get_db

router = APIRouter()


@router.get("/{correlation_id}")
def trace_lookup(correlation_id: str, db: Session = Depends(get_db)):
    events = db.query(Event).filter(Event.correlation_id == correlation_id).order_by(Event.created_at).all()
    costs = db.query(CostRecord).filter(CostRecord.correlation_id == correlation_id).all()
    evaluations = db.query(Evaluation).filter(Evaluation.correlation_id == correlation_id).all()
    if not events and not costs and not evaluations:
        raise HTTPException(status_code=404, detail="Trace not found")
    return {
        "correlation_id": correlation_id,
        "events": [
            {"id": e.id, "event_type": e.event_type, "source": e.source, "payload": e.payload, "created_at": e.created_at.isoformat()}
            for e in events
        ],
        "costs": [
            {"provider": c.provider, "model": c.model, "input_tokens": c.input_tokens, "output_tokens": c.output_tokens, "cost": c.cost}
            for c in costs
        ],
        "evaluations": [
            {"evaluator": e.evaluator, "passed": bool(e.passed), "score": e.score, "details": e.details}
            for e in evaluations
        ],
    }
