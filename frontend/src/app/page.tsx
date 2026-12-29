import Link from "next/link";

export default function Home() {
  return (
    <main style={{ padding: 32 }}>
      <h1>AgentMesh Monitor</h1>
      <nav style={{ display: "flex", gap: 16 }}>
        <Link href="/governance">Governance</Link>
        <Link href="/costs">Costs</Link>
        <Link href="/traces">Traces</Link>
      </nav>
    </main>
  );
}

