"use client";

import { useState } from "react";

export default function TracesPage() {
  const [correlationId, setCorrelationId] = useState("");
  const [trace, setTrace] = useState<any>(null);
  const [error, setError] = useState("");

  async function lookup() {
    setError("");
    setTrace(null);
    const base = process.env.NEXT_PUBLIC_MONITOR_API_URL || "http://localhost:8002";
    const response = await fetch(`${base}/api/v1/traces/${encodeURIComponent(correlationId)}`);
    if (!response.ok) {
      setError(response.status === 404 ? "Trace not found" : "Unable to load trace");
      return;
    }
    setTrace(await response.json());
  }

  return (
    <main style={{ padding: 32 }}>
      <h1>Trace inspection</h1>
      <div style={{ display: "flex", gap: 8 }}>
        <input aria-label="Correlation ID" value={correlationId} onChange={(event) => setCorrelationId(event.target.value)} placeholder="Correlation ID" />
        <button onClick={lookup}>Inspect</button>
      </div>
      {error && <p>{error}</p>}
      {trace && (
        <section>
          <h2>{trace.correlation_id}</h2>
          <h3>Events ({trace.events.length})</h3>
          <pre style={{ background: "white", padding: 16, overflow: "auto" }}>{JSON.stringify(trace, null, 2)}</pre>
        </section>
      )}
    </main>
  );
}
