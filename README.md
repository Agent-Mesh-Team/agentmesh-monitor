# AgentMesh Monitor

Local-first observability and governance service.

## Run with the API gateway stack

From `AGENTMESH_API_GATEWAY`:

```sh
docker compose up monitor-aInside the `admin` repository, build a free, local-first control-plane service with a FastAPI backend and a TypeScript frontend:
1. `backend/` (FastAPI, Swagger at /docs):
   - Health endpoint (`GET /health`) and `X-Request-ID` middleware.
   - Endpoints for roles/permissions (`/api/v1/roles`), tool allow-lists & approval policies (`/api/v1/policies`), workspace quotas (`/api/v1/quotas`), and an agent kill-switch (`/api/v1/kill-switch`).
   - RBAC guard helper (`viewer`, `operator`, `approver`, `admin`) and PostgreSQL SQLAlchemy models/migrations.
   - `Dockerfile` (exposing 8001), `pyproject.toml`, `.env.example`, and `pytest` tests.
2. `frontend/` (TypeScript React/Next.js):
   - Admin routes for `/roles`, `/policies`, and `/quotas` with clean mock/API-backed tables and policy toggle forms.
   - `Dockerfile`, `package.json`, `tsconfig.json`, and `README.md`.
Keep implementations clean, modular, and free of paid SaaS dependencies.pi monitor-web postgres
```

- API: http://localhost:8002
- Swagger: http://localhost:8002/docs
- Frontend: http://localhost:3002

The Compose stack uses PostgreSQL; `DATABASE_URL` can point to another PostgreSQL instance or a local SQLite database for development.
