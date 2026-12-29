def exact_match(predictions: list[str], references: list[str]) -> float:
    if not references: return 0.0
    return sum(p.strip().lower() == r.strip().lower() for p, r in zip(predictions, references)) / len(references)

def tool_call_accuracy(predicted: list[dict], expected: list[dict]) -> float:
    """Fraction of expected tool calls matched by name and arguments."""
    if not expected: return 1.0 if not predicted else 0.0
    matched = 0
    remaining = list(predicted)
    for exp in expected:
        for i, pred in enumerate(remaining):
            if pred.get("name") == exp.get("name") and pred.get("arguments", {}) == exp.get("arguments", {}):
                matched += 1; remaining.pop(i); break
    return matched / len(expected)

def hallucination_rate(claims: list[str], supported: list[bool]) -> float:
    if not claims: return 0.0
    return sum(1 for s in supported if not s) / len(claims)

def task_completion(results: list[bool]) -> float:
    return sum(results) / len(results) if results else 0.0
