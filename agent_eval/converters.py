"""Converters from common harness log shapes into EvalRecord dicts."""
from .schema import EvalRecord

def from_lm_eval(log: dict, timestamp: str) -> dict:
    results = log.get("results", {})
    benchmark = next(iter(results), "unknown")
    metrics = results.get(benchmark, {})
    metric = next((k for k in metrics if not k.endswith("_stderr")), "acc")
    return EvalRecord(model=log.get("model_name", "unknown"), benchmark=benchmark,
                      metric=metric, score=float(metrics.get(metric, 0.0)),
                      timestamp=timestamp, harness="lm-evaluation-harness").to_dict()

def from_inspect(log: dict, timestamp: str) -> dict:
    scores = log.get("results", {}).get("scores", [{}])
    first = scores[0] if scores else {}
    metrics = first.get("metrics", {})
    metric = next(iter(metrics), "accuracy")
    value = metrics.get(metric, {}).get("value", 0.0)
    return EvalRecord(model=log.get("eval", {}).get("model", "unknown"),
                      benchmark=log.get("eval", {}).get("task", "unknown"),
                      metric=metric, score=float(value), timestamp=timestamp,
                      harness="inspect").to_dict()
