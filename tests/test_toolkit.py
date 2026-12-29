from agent_eval.schema import validate_record, EvalRecord
from agent_eval.metrics import tool_call_accuracy, exact_match, hallucination_rate
from agent_eval.converters import from_lm_eval, from_inspect

def test_valid_record():
    r = EvalRecord("gpt-x", "mmlu", "acc", 0.85, "2026-12-29T00:00:00Z").to_dict()
    assert validate_record(r) == []

def test_missing_and_range():
    assert validate_record({"model": "m"}) != []
    r = EvalRecord("m", "b", "acc", 1.5, "t").to_dict()
    assert any("score" in e for e in validate_record(r))

def test_tool_call_accuracy():
    pred = [{"name": "search", "arguments": {"q": "x"}}, {"name": "calc", "arguments": {}}]
    exp = [{"name": "search", "arguments": {"q": "x"}}, {"name": "fetch", "arguments": {}}]
    assert tool_call_accuracy(pred, exp) == 0.5

def test_exact_match_and_hallucination():
    assert exact_match(["Yes", "no"], ["yes", "yes"]) == 0.5
    assert hallucination_rate(["a", "b"], [True, False]) == 0.5

def test_converters():
    r = from_lm_eval({"model_name": "m", "results": {"mmlu": {"acc": 0.8, "acc_stderr": 0.01}}}, "t")
    assert r["benchmark"] == "mmlu" and r["score"] == 0.8 and validate_record(r) == []
    r2 = from_inspect({"eval": {"model": "m", "task": "gsm8k"},
                       "results": {"scores": [{"metrics": {"accuracy": {"value": 0.9}}}]}}, "t")
    assert r2["score"] == 0.9 and validate_record(r2) == []
