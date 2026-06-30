from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from pengyi_harness.backtest import REQUIRED_METRIC_KEYS
from pengyi_harness.task_schema import TaskSchema


RUBRIC_KEYS = [
    "task_understanding",
    "reproducibility",
    "tool_use_correctness",
    "financial_reasoning",
    "limitation_awareness",
    "report_clarity",
    "next_step_usefulness",
]


def evaluate_run(
    task: TaskSchema,
    metrics: dict[str, Any],
    trace: dict[str, Any],
) -> dict[str, Any]:
    """Evaluate one harness run with deterministic rules."""

    constraint_text = " ".join(task.constraints).lower()
    metadata_text = " ".join(str(value).lower() for value in task.metadata.values())
    metric_keys = set(metrics)
    trace_steps = trace.get("steps", [])
    statuses = [step.get("status") for step in trace_steps if isinstance(step, dict)]

    scores = {
        "task_understanding": _score_bool(
            bool(task.question and task.constraints and task.expected_outputs)
        ),
        "reproducibility": _score_bool(
            "synthetic" in constraint_text
            and "synthetic" in metadata_text
            and bool(trace_steps)
        ),
        "tool_use_correctness": _score_bool(
            len(trace_steps) >= 5 and all(status == "success" for status in statuses)
        ),
        "financial_reasoning": _score_bool(REQUIRED_METRIC_KEYS.issubset(metric_keys)),
        "limitation_awareness": _score_bool(
            "do not use live market data" in constraint_text
            and "do not make trading recommendations" in constraint_text
        ),
        "report_clarity": _score_bool(
            "report.md" in task.expected_outputs and REQUIRED_METRIC_KEYS.issubset(metric_keys)
        ),
        "next_step_usefulness": 4,
    }

    weaknesses: list[str] = []
    if metrics.get("num_periods", 0) <= 0:
        weaknesses.append("No valid backtest periods were produced.")
        scores["financial_reasoning"] = min(scores["financial_reasoning"], 2)
    if not trace_steps:
        weaknesses.append("Trace log has no recorded workflow steps.")

    if not weaknesses:
        weaknesses.append("MVP evaluator is rule-based and does not assess deep report faithfulness.")

    strengths = [
        "Synthetic-only workflow avoids private data and live trading claims.",
        "Trace log makes the run inspectable.",
        "Metrics, report, and evaluation are generated as separate artifacts.",
    ]
    suggested_improvements = [
        "Add report faithfulness checks against trace and metrics.",
        "Add multiple benchmark tasks with known expected behavior.",
        "Integrate an optional LLM planner while keeping deterministic tool outputs.",
    ]

    total_score = int(sum(scores.values()))
    max_score = 5 * len(RUBRIC_KEYS)
    return {
        "scores": scores,
        "total_score": total_score,
        "max_score": max_score,
        "strengths": strengths,
        "weaknesses": weaknesses,
        "suggested_improvements": suggested_improvements,
    }


def save_evaluation(evaluation: dict[str, Any], path: str | Path) -> None:
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        json.dump(evaluation, f, indent=2, ensure_ascii=False)


def _score_bool(condition: bool) -> int:
    return 5 if condition else 1
