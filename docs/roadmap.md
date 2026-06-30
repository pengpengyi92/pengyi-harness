# Roadmap

## Phase 0: Deterministic Harness MVP

Build a small reproducible workflow with synthetic data, trace logs, report
generation, and rule-based evaluation.

## Phase 1: LLM Planner Integration

Add an optional planner that can select tools, propose experiment variants, and
draft report sections while preserving deterministic tool outputs and traces.

## Phase 2: Multi-Agent Research Workflow

Separate planner, researcher, evaluator, and reviewer roles. Keep all tool calls
and decisions inspectable.

## Phase 3: Richer Financial Research Benchmark Tasks

Add benchmark tasks for macro research, factor diagnostics, paper-to-code
translation, risk decomposition, and report critique. Continue using public or
synthetic data only.

## Phase 4: Web UI / Hosted Demo

Expose a small hosted interface for uploading task JSON, running the harness,
and inspecting outputs.
