from __future__ import annotations

from pathlib import Path
from typing import Any

from pengyi_harness.task_schema import TaskSchema


def generate_report(task: TaskSchema, metrics: dict[str, Any]) -> str:
    """Generate a concise research-style Markdown report."""

    metric_lines = "\n".join(
        f"- `{key}`: {value:.6f}" if isinstance(value, float) else f"- `{key}`: {value}"
        for key, value in metrics.items()
    )

    return f"""# Quant Research Agent Harness Report

## Research Question

{task.question}

## Setup

- Data policy: synthetic data only
- Universe: deterministic toy equity universe
- Workflow type: deterministic agent harness
- Expected outputs: {", ".join(task.expected_outputs)}

## Factor Definition

The factor is a simple 20-day momentum signal:

```text
momentum = price_today / price_20_business_days_ago - 1
```

Each day, the toy backtest ranks assets by momentum, goes long the top bucket,
short the bottom bucket, and measures the next-day top-minus-bottom return.

## Simulation Results

{metric_lines}

## Interpretation

The result shows how a harness can turn a research question into reproducible
artifacts. Any apparent signal comes from synthetic data and should be treated
only as a workflow demonstration.

## Limitations

- Uses synthetic data only.
- Does not include transaction costs.
- Does not include capacity constraints.
- Does not make a real alpha claim.
- Is not suitable for live trading use.

## Next Steps

- Add richer benchmark tasks.
- Add optional LLM planning while preserving deterministic tool traces.
- Add stronger evaluation checks for report faithfulness and constraint
  compliance.
"""


def save_report(report: str, path: str | Path) -> None:
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report, encoding="utf-8")
