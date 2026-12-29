from typing import Any

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db.models import Evaluation
from app.db.session import get_db
from evaluators.faithfulness import faithfulness_check
from evaluators.latency_check import latency_check

router = APIRouter()


class EvalInput(BaseModel):
    correlation_id: str | None = None
    evaluator: str
    payload: dict[str, Any]


@router.post("", status_code=201)
def run_evaluation(item: EvalInput, db: Session = Depends(get_db)):
    if item.evaluator == "faithfulness":
        result = faithfulness_check(item.payload)
    elif item.evaluator == "latency":
        result = latency_check(item.payload)
    else:
        result = {"passed": False, "score": 0.0, "details": {"error": "Unknown evaluator"}}
    report = Evaluation(
        correlation_id=item.correlation_id,
        evaluator=item.evaluator,
        passed=int(result["passed"]),
        score=float(result["score"]),
        details=result["details"],
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    return {"id": report.id, "passed": bool(report.passed), "score": report.score, "details": report.details}


@router.get("")
def list_evaluations(db: Session = Depends(get_db)):
    rows = db.query(Evaluation).order_by(Evaluation.created_at.desc()).limit(500).all()
    return [
        {"id": r.id, "correlation_id": r.correlation_id, "evaluator": r.evaluator, "passed": bool(r.passed), "score": r.score, "details": r.details}
        for r in rows
    ]
