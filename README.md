# Agent Eval Toolkit

Schema-validated evaluation records and metrics for LLM agents — built from
production experience running eval harnesses for multi-agent platforms
(tool-call accuracy, hallucination checks, LLM-as-a-Judge, regression tests).

## Why
Eval results scattered across scripts and dashboards, with inconsistent
metadata, cannot be compared or reproduced. This toolkit enforces a small,
versioned record schema at submission time and provides the agent-specific
metrics that generic accuracy misses.

## Features
- **Record schema + validation** — required fields, types, score range,
  provenance metadata; CLI validator suitable for CI / PR checks
- **Agent metrics** — tool-call accuracy (name + arguments), exact match,
  hallucination rate, task completion
- **Harness converters** — lm-evaluation-harness and Inspect log shapes
  converted into the shared record format
- **CI** — GitHub Actions runs tests and validates the sample record

## Quick start
```bash
pip install -e .
python -m agent_eval.cli validate examples/sample_record.json
python -m pytest -q
```

```python
from agent_eval import validate_record, tool_call_accuracy

record = {"model": "agent-v1", "benchmark": "tool-use", "metric": "tool_call_accuracy",
          "score": 0.87, "timestamp": "2026-12-29T00:00:00Z"}
assert validate_record(record) == []
print(tool_call_accuracy([{"name": "search", "arguments": {"q": "x"}}],
                         [{"name": "search", "arguments": {"q": "x"}}]))  # 1.0
```

## Roadmap
- Duplicate-record detection and canonicalisation for submission pipelines
- Confidence-interval metadata (method, standard error) in the schema
- Golden-file converter tests so harness upgrades cannot silently change records
- LLM-as-a-Judge scorer with inter-rater agreement reporting

## Author
Kapuluru Dileep — SDE-3, Senior Java & Agentic AI Platform Engineer.
Multi-tenant multi-agent platforms, Kafka, AWS, LangGraph, MCP, RAG, LLM evals.
