from __future__ import annotations

import json

import pytest

from pengyi_harness.task_schema import TaskSchema


def test_loads_example_task() -> None:
    task = TaskSchema.from_json("examples/quant_research_task.json")
    assert task.task_id == "toy_momentum_quant_research_001"
    assert task.question
    assert "report.md" in task.expected_outputs


def test_validates_non_empty_question() -> None:
    task = TaskSchema(
        task_id="x",
        question="What should be tested?",
        constraints=[],
        expected_outputs=["report.md"],
    )
    task.validate()


def test_missing_required_fields_raise(tmp_path) -> None:
    path = tmp_path / "bad_task.json"
    path.write_text(json.dumps({"task_id": "bad"}), encoding="utf-8")
    with pytest.raises(ValueError, match="missing required fields"):
        TaskSchema.from_json(path)
