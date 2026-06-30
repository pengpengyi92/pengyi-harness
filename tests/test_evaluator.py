from __future__ import annotations

from pengyi_harness.evaluator import RUBRIC_KEYS, evaluate_run
from pengyi_harness.task_schema import TaskSchema


def test_evaluation_shape_and_score_ranges() -> None:
    task = TaskSchema.from_json("examples/quant_research_task.json")
    metrics = {
        "annualized_return": 0.1,
        "annualized_volatility": 0.2,
        "sharpe": 0.5,
        "max_drawdown": -0.05,
        "hit_rate": 0.52,
        "num_periods": 100,
    }
    trace = {
        "steps": [
            {"status": "success"},
            {"status": "success"},
            {"status": "success"},
            {"status": "success"},
            {"status": "success"},
        ]
    }
    evaluation = evaluate_run(task, metrics, trace)
    assert {"scores", "total_score", "strengths", "weaknesses", "suggested_improvements"}.issubset(evaluation)
    assert set(RUBRIC_KEYS) == set(evaluation["scores"])
    assert all(1 <= score <= 5 for score in evaluation["scores"].values())
