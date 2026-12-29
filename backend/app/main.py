from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.api.v1 import costs, events, evals, traces
from app.db.session import init_db

app = FastAPI(title="AgentMesh Monitor", version="0.1.0", docs_url="/docs")


@app.middleware("http")
async def request_id_middleware(request: Request, call_next):
    request_id = request.headers.get("X-Request-ID") or str(uuid4())
    request.state.request_id = request_id
    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    return response


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/health")
def health():
    return {"status": "ok", "service": "monitor"}


app.include_router(events.router, prefix="/api/v1/events", tags=["events"])
app.include_router(costs.router, prefix="/api/v1/costs", tags=["costs"])
app.include_router(traces.router, prefix="/api/v1/traces", tags=["traces"])
app.include_router(evals.router, prefix="/api/v1/evals", tags=["evaluations"])
