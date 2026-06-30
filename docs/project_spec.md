# Project Spec

## Problem Statement

Agent demos often look impressive while hiding the exact task, tools, traces,
intermediate artifacts, and evaluation criteria. For research workflows, this is
not enough. A reviewer needs to see whether the system followed the task,
respected constraints, produced reproducible outputs, and stated limitations.

`pengyi-harness` solves this at MVP scale by building a deterministic harness for
a toy quant research workflow.

## Reviewer Persona

The intended reviewer is an AI infrastructure, agent harness, AI + quant, or
evaluation engineer who wants to understand the project within a few minutes.
They care about:

- clean repository structure
- task contracts
- deterministic behavior
- traceability
- evaluation thinking
- financial reasoning boundaries
- public-safe presentation

## System Components

- Task schema: structured JSON input with constraints and expected outputs
- Synthetic data generator: reproducible toy equity universe
- Factor module: simple 20-day momentum computation
- Backtest module: equal-weight top-minus-bottom long-short simulation
- Trace logger: workflow step log
- Report generator: human-readable research artifact
- Evaluator: deterministic rubric scoring
- CLI runner: one command to execute the full workflow

## Artifact Outputs

The runner creates four artifacts:

- `trace.json`: workflow steps and summaries
- `metrics.json`: numeric backtest metrics
- `report.md`: research-style report
- `evaluation.json`: rubric scores, strengths, weaknesses, and improvements

## Success Criteria

The project succeeds when a reviewer can clone the repository, install it, run
tests, execute the demo, and inspect outputs without needing any private data,
external APIs, paid services, or domain-specific credentials.
