CREATE TABLE IF NOT EXISTS monitor_events (
    id SERIAL PRIMARY KEY,
    correlation_id VARCHAR(128) NOT NULL,
    event_type VARCHAR(128) NOT NULL,
    source VARCHAR(128),
    payload JSONB NOT NULL DEFAULT '{}',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS ix_monitor_events_correlation_id ON monitor_events(correlation_id);

CREATE TABLE IF NOT EXISTS monitor_costs (
    id SERIAL PRIMARY KEY,
    correlation_id VARCHAR(128),
    provider VARCHAR(128) NOT NULL,
    model VARCHAR(128) NOT NULL,
    input_tokens INTEGER NOT NULL DEFAULT 0,
    output_tokens INTEGER NOT NULL DEFAULT 0,
    api_calls INTEGER NOT NULL DEFAULT 1,
    cost DOUBLE PRECISION NOT NULL DEFAULT 0,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS ix_monitor_costs_correlation_id ON monitor_costs(correlation_id);

CREATE TABLE IF NOT EXISTS monitor_evaluations (
    id SERIAL PRIMARY KEY,
    correlation_id VARCHAR(128),
    evaluator VARCHAR(128) NOT NULL,
    passed INTEGER NOT NULL,
    score DOUBLE PRECISION NOT NULL,
    details JSONB NOT NULL DEFAULT '{}',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS ix_monitor_evaluations_correlation_id ON monitor_evaluations(correlation_id);
