# Harness Design

## Why Harness Matters For Agents

An agent is only useful when its behavior can be bounded, inspected, and
evaluated. A harness provides the structure around the agent: task definition,
tool contracts, trace capture, artifact production, and evaluation. Without that
structure, a demo may be persuasive but difficult to trust or improve.

## Loop Design

```text
task -> tools -> trace -> report -> evaluation
```

- `task`: the explicit research question, constraints, and expected outputs
- `tools`: deterministic modules that perform narrow pieces of work
- `trace`: a durable record of each workflow step
- `report`: a human-readable research artifact
- `evaluation`: a rule-based check of task completion and reasoning quality

## Deterministic First, LLM Later

This MVP deliberately avoids LLM calls. The goal is to make the harness logic
auditable before adding a planner. Later, an LLM planner can choose tools,
propose research variants, or draft interpretations, but the surrounding harness
should still preserve traces, constraints, and evaluation.

## Extending To Real Agent Tool Use

The current modules can be wrapped as tools in a future agent runtime. A planner
could call:

- `generate_toy_prices`
- `compute_momentum`
- `run_long_short_backtest`
- `generate_report`
- `evaluate_run`

For public demos, the same synthetic-only policy should remain. Real financial
data, private alpha, broker integrations, and customer information should stay
outside this repository.
