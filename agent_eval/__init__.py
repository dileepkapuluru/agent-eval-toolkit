"""Agent Eval Toolkit: schema-validated evaluation records and metrics for LLM agents."""
from .schema import EvalRecord, validate_record
from .metrics import tool_call_accuracy, exact_match, hallucination_rate, task_completion
__all__ = ["EvalRecord", "validate_record", "tool_call_accuracy", "exact_match", "hallucination_rate", "task_completion"]
