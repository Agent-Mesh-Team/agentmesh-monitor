from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.db.models import CostRecord
from app.db.session import get_db

router = APIRouter()


class CostInput(BaseModel):
    correlation_id: str | None = None
    provider: str = Field(min_length=1)
    model: str = Field(min_length=1)
    input_tokens: int = Field(default=0, ge=0)
    output_tokens: int = Field(default=0, ge=0)
    api_calls: int = Field(default=1, ge=0)
    cost: float = Field(default=0.0, ge=0)


@router.post("", status_code=201)
def add_cost(item: CostInput, db: Session = Depends(get_db)):
    record = CostRecord(**item.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return {"id": record.id, "cost": record.cost}


@router.get("")
def cost_summary(db: Session = Depends(get_db)):
    totals = db.query(
        func.coalesce(func.sum(CostRecord.cost), 0),
        func.coalesce(func.sum(CostRecord.input_tokens), 0),
        func.coalesce(func.sum(CostRecord.output_tokens), 0),
        func.coalesce(func.sum(CostRecord.api_calls), 0),
    ).one()
    return {
        "total_cost": float(totals[0]),
        "input_tokens": int(totals[1]),
        "output_tokens": int(totals[2]),
        "api_calls": int(totals[3]),
    }
