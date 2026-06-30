# Presentation Script

## 30-Second Version

`pengyi-harness` is a public Agent Harness demo for AI + quant research. It does
not try to be a trading system. Instead, it shows the infrastructure loop around
an agent workflow: task schema, deterministic tools, synthetic data, trace logs,
research report generation, and rule-based evaluation.

The key point is inspectability. A reviewer can see the task, every workflow
step, the generated metrics, the report, and the evaluation criteria.

## 1-Minute Version

The project demonstrates how I think about agent infrastructure. Before adding a
large model planner, I first build a deterministic harness around a toy quant
research task. The workflow loads a JSON task, validates constraints, generates
synthetic prices, computes a 20-day momentum factor, runs a simple long-short
backtest, saves metrics, writes a report, evaluates the run, and records the
whole process in a trace log.

This is public-safe by design: synthetic data only, no broker APIs, no live
market data, no private alpha, and no investment advice. The quant task is only
the domain wrapper. The deeper point is the harness pattern: task -> tools ->
trace -> report -> evaluation.

## 3-Minute Version

`pengyi-harness` is my small public demonstration of Agent Harness thinking in a
financial research setting.

Many agent demos focus on a final answer, but the hard engineering problem is
whether the workflow is bounded, inspectable, reproducible, and evaluatable. This
project builds that structure first, without hiding behind a black-box LLM.

The task is intentionally simple: evaluate whether a 20-day momentum factor has
signal in a synthetic equity universe. The system runs a deterministic workflow:

1. Load a task JSON with question, constraints, expected outputs, and metadata.
2. Generate reproducible synthetic price data.
3. Compute a momentum factor.
4. Run a toy long-short backtest with no lookahead.
5. Save metrics.
6. Generate a research-style report.
7. Evaluate the run with a deterministic rubric.
8. Save a trace log of the whole workflow.

The generated artifacts are:

- `trace.json`
- `metrics.json`
- `report.md`
- `evaluation.json`

The main design decision is to separate the research domain from the harness
infrastructure. The quant example gives the project a realistic workflow shape,
but the harness pattern could later support paper-to-code, research automation,
LLM planner evaluation, or multi-agent workflows.

Future versions can add an LLM planner, richer benchmark tasks, report
faithfulness checks, and a hosted UI. But the base layer remains deterministic:
task contracts, tools, traces, reports, and evaluations.

## Reviewer Points

- This is an infrastructure demo, not a trading demo.
- The financial domain is used to make the workflow realistic and evaluatable.
- The public version avoids private data and real alpha claims.
- The deterministic MVP is a foundation for later LLM planning.
- The evaluator is rule-based first, with LLM-as-judge left as a later extension.
