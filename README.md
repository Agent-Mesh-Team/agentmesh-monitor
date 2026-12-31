# AgentMesh Monitor

Local-first observability and governance service.

Clone the Agent Mesh repositories side by side and start the stack from [AGENTMESH_API_GATEWAY](https://github.com/Agent-Mesh-Team/AGENTMESH_API_GATEWAY). The web UI is at [localhost:8080/monitor](http://localhost:8080/monitor) and the API is routed through `/api/monitor/`.

The API uses PostgreSQL in Compose. For local development, `DATABASE_URL` can point to another PostgreSQL instance or a local SQLite database.
