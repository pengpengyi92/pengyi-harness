from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


@dataclass
class TraceStep:
    step_id: int
    step_name: str
    inputs_summary: str
    outputs_summary: str
    status: str
    notes: str = ""


class TraceLogger:
    def __init__(self) -> None:
        self.project_name = "pengyi-harness"
        self.timestamp_utc = datetime.now(timezone.utc).isoformat()
        self.steps: list[TraceStep] = []

    def log_step(
        self,
        step_name: str,
        inputs_summary: str,
        outputs_summary: str,
        status: str = "success",
        notes: str = "",
    ) -> None:
        if status not in {"success", "warning", "error"}:
            raise ValueError("status must be one of: success, warning, error.")
        self.steps.append(
            TraceStep(
                step_id=len(self.steps) + 1,
                step_name=step_name,
                inputs_summary=inputs_summary,
                outputs_summary=outputs_summary,
                status=status,
                notes=notes,
            )
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "project_name": self.project_name,
            "timestamp_utc": self.timestamp_utc,
            "num_steps": len(self.steps),
            "steps": [asdict(step) for step in self.steps],
        }

    def save(self, path: str | Path) -> None:
        output_path = Path(path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, indent=2, ensure_ascii=False)
