async function getEvaluations() {
  const base = process.env.MONITOR_API_URL || "http://monitor-api:8002";
  try {
    const response = await fetch(`${base}/api/v1/evals`, { cache: "no-store" });
    return response.ok ? await response.json() : [];
  } catch {
    return [];
  }
}

export default async function GovernancePage() {
  const evaluations = await getEvaluations();
  return (
    <main style={{ padding: 32 }}>
      <h1>Governance</h1>
      <p>Evaluation reports and local policy status.</p>
      {evaluations.length === 0 ? <p>No evaluation reports yet.</p> : (
        <table style={{ borderCollapse: "collapse", width: "100%" }}>
          <thead><tr><th align="left">Evaluator</th><th align="left">Score</th><th align="left">Passed</th></tr></thead>
          <tbody>{evaluations.map((item: any) => (
            <tr key={item.id}><td>{item.evaluator}</td><td>{item.score}</td><td>{item.passed ? "Yes" : "No"}</td></tr>
          ))}</tbody>
        </table>
      )}
    </main>
  );
}
