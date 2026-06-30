# Evaluation Rubric

The MVP evaluator is deterministic and rule-based. It is not an LLM judge. This
keeps scoring reproducible and makes every assumption inspectable.

Each dimension is scored from 1 to 5.

## Dimensions

### task_understanding

Checks whether the task contains a clear question, constraints, and expected
outputs.

### reproducibility

Checks whether the task and run are deterministic, synthetic-only, and traceable.

### tool_use_correctness

Checks whether the trace contains successful workflow steps and expected
artifacts.

### financial_reasoning

Checks whether the run produced core quant metrics and avoided real alpha claims.

### limitation_awareness

Checks whether the task constraints and report policy mention synthetic data, no
live trading, and no investment advice.

### report_clarity

Checks whether the expected report artifact is included and the run produced
interpretable metrics.

### next_step_usefulness

Checks whether the project produces actionable improvements rather than only a
score.

## Scoring Philosophy

The evaluator is intentionally conservative. A high score means the run is
clear, reproducible, and safe for public demonstration. It does not mean the toy
factor is profitable or useful for trading.
