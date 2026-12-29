import re


def _tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def faithfulness_check(payload: dict) -> dict:
    """Starter grounding check: lexical overlap is not a substitute for semantic NLI."""
    answer = str(payload.get("answer", ""))
    context = str(payload.get("context", ""))
    answer_tokens = _tokens(answer)
    context_tokens = _tokens(context)
    overlap = len(answer_tokens & context_tokens)
    denominator = max(len(answer_tokens), 1)
    score = overlap / denominator
    threshold = float(payload.get("threshold", 0.5))
    return {
        "passed": score >= threshold,
        "score": round(score, 4),
        "details": {"answer_tokens": len(answer_tokens), "context_tokens": len(context_tokens), "overlap": overlap, "threshold": threshold},
    }
