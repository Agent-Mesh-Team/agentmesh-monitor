# AgentMesh Monitor

Local-first observability and governance service.

## Run with the API gateway stack

The monitor can be run as part of the workspace gateway stack. From
`AGENTMESH_API_GATEWAY`:

```powershell
docker compose up -d postgres monitor-api monitor-web
```

- API: http://localhost:8002
- Swagger: http://localhost:8002/docs
- Frontend: http://localhost:3002

## Run standalone from this repository

The monitor repository contains its own Compose configuration and can be started
without the gateway repository:

```powershell
cd C:\Users\Zishan\Documents\GitHub\agentmesh-monitor
docker compose up -d --build
docker compose ps
```

This starts the monitor PostgreSQL database, API, and web UI. Use only the
gateway or standalone command, not both at the same time, unless their ports
and project names are configured not to conflict.

The Compose stack uses PostgreSQL; `DATABASE_URL` can point to another PostgreSQL instance or a local SQLite database for development.
