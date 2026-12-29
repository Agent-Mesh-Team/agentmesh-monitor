export default function Home() {
  return (
    <main style={{ padding: 32 }}>
      <h1>AgentMesh Monitor</h1>
      <nav style={{ display: "flex", gap: 16 }}>
        <a href="/governance">Governance</a>
        <a href="/costs">Costs</a>
        <a href="/traces">Traces</a>
      </nav>
    </main>
  );
}
