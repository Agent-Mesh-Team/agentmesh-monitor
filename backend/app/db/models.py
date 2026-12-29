from datetime import datetime

from sqlalchemy import JSON, Column, DateTime, Float, Integer, String, Text

from app.db.session import Base


class Event(Base):
    __tablename__ = "monitor_events"

    id = Column(Integer, primary_key=True)
    correlation_id = Column(String(128), index=True, nullable=False)
    event_type = Column(String(128), nullable=False)
    source = Column(String(128), nullable=True)
    payload = Column(JSON, nullable=False, default=dict)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)


class CostRecord(Base):
    __tablename__ = "monitor_costs"

    id = Column(Integer, primary_key=True)
    correlation_id = Column(String(128), index=True, nullable=True)
    provider = Column(String(128), nullable=False)
    model = Column(String(128), nullable=False)
    input_tokens = Column(Integer, nullable=False, default=0)
    output_tokens = Column(Integer, nullable=False, default=0)
    api_calls = Column(Integer, nullable=False, default=1)
    cost = Column(Float, nullable=False, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)


class Evaluation(Base):
    __tablename__ = "monitor_evaluations"

    id = Column(Integer, primary_key=True)
    correlation_id = Column(String(128), index=True, nullable=True)
    evaluator = Column(String(128), nullable=False)
    passed = Column(Integer, nullable=False)
    score = Column(Float, nullable=False)
    details = Column(JSON, nullable=False, default=dict)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
