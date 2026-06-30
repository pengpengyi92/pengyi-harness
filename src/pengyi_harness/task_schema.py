from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class TaskSchema:
    """Structured contract for one harness run."""

    task_id: str
    question: str
    constraints: list[str]
    expected_outputs: list[str]
    metadata: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_json(cls, path: str | Path) -> "TaskSchema":
        task_path = Path(path)
        with task_path.open("r", encoding="utf-8") as f:
            data = json.load(f)

        if not isinstance(data, dict):
            raise ValueError("Task JSON must contain an object.")

        required_fields = ["task_id", "question", "constraints", "expected_outputs"]
        missing = [field_name for field_name in required_fields if field_name not in data]
        if missing:
            raise ValueError(f"Task JSON missing required fields: {', '.join(missing)}")

        task = cls(
            task_id=data["task_id"],
            question=data["question"],
            constraints=data["constraints"],
            expected_outputs=data["expected_outputs"],
            metadata=data.get("metadata") or {},
        )
        task.validate()
        return task

    def validate(self) -> None:
        if not isinstance(self.task_id, str) or not self.task_id.strip():
            raise ValueError("task_id must be a non-empty string.")
        if not isinstance(self.question, str) or not self.question.strip():
            raise ValueError("question must be a non-empty string.")
        if not isinstance(self.constraints, list):
            raise ValueError("constraints must be a list.")
        if not all(isinstance(item, str) for item in self.constraints):
            raise ValueError("constraints must contain only strings.")
        if not isinstance(self.expected_outputs, list) or not self.expected_outputs:
            raise ValueError("expected_outputs must be a non-empty list.")
        if not all(isinstance(item, str) for item in self.expected_outputs):
            raise ValueError("expected_outputs must contain only strings.")
        if self.metadata is None:
            self.metadata = {}
        if not isinstance(self.metadata, dict):
            raise ValueError("metadata must be a dictionary.")
