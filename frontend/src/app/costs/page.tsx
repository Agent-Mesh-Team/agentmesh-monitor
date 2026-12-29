async function getCosts() {
  const base = process.env.MONITOR_API_URL || "http://monitor-api:8002";
  try {
    const response = await fetch(`${base}/api/v1/costs`, { cache: "no-store" });
    return response.ok ? await response.json() : null;
  } catch {
    return null;
  }
}

export default async function CostsPage() {
  const costs = await getCosts();
  const summary = costs || { total_cost: 0, input_tokens: 0, output_tokens: 0, api_calls: 0 };
  return (
    <main style={{ padding: 32 }}>
      <h1>Cost ledger</h1>
      <div style={{ display: "grid", gridTemplateColumns: "repeat(4, minmax(120px, 1fr))", gap: 16 }}>
        {[
          ["Total cost", `$${Number(summary.total_cost).toFixed(4)}`],
          ["Input tokens", summary.input_tokens],
          ["Output tokens", summary.output_tokens],
          ["API calls", summary.api_calls],
        ].map(([label, value]) => (
          <section key={String(label)} style={{ background: "white", padding: 16, borderRadius: 8 }}>
            <div>{label}</div><strong>{value}</strong>
          </section>
        ))}
      </div>
    </main>
  );
}
