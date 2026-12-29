def latency_check(payload: dict) -> dict:
    latency_ms = float(payload.get("latency_ms", 0))
    threshold_ms = float(payload.get("threshold_ms", 1000))
    score = 1.0 if latency_ms <= threshold_ms else max(0.0, threshold_ms / max(latency_ms, 0.001))
    return {
        "passed": latency_ms <= threshold_ms,
        "score": round(score, 4),
        "details": {"latency_ms": latency_ms, "threshold_ms": threshold_ms},
    }
