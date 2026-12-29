# AgentMesh Monitor

Local-first observability and governance service.

Start the stack from the [workspace root](../README.md). The web UI is at [localhost:8080/monitor](http://localhost:8080/monitor) and the API is routed through `/api/monitor/`.

The API uses PostgreSQL in Compose. For local development, `DATABASE_URL` can point to another PostgreSQL instance or a local SQLite database.
