from dataclasses import dataclass, field, asdict
from typing import Any

REQUIRED = ["model", "benchmark", "metric", "score", "timestamp"]

@dataclass
class EvalRecord:
    model: str
    benchmark: str
    metric: str
    score: float
    timestamp: str
    harness: str = "custom"
    metadata: dict[str, Any] = field(default_factory=dict)
    def to_dict(self): return asdict(self)

def validate_record(record: dict) -> list[str]:
    """Return a list of validation errors; empty means valid. Mirrors the
    schema-first approach used by shared eval databases: required fields,
    types, score range, and provenance metadata."""
    errors = []
    for f in REQUIRED:
        if f not in record or record[f] in (None, ""):
            errors.append(f"missing required field: {f}")
    if "score" in record:
        s = record["score"]
        if not isinstance(s, (int, float)) or isinstance(s, bool):
            errors.append("score must be a number")
        elif not 0.0 <= float(s) <= 1.0:
            errors.append("score must be within [0, 1]")
    if "metadata" in record and not isinstance(record["metadata"], dict):
        errors.append("metadata must be an object")
    return errors
