# Pengyi Harness

Agent Harness x Quant Research x Evaluation

`pengyi-harness` is a small public portfolio project that demonstrates how an
agent-style research workflow can be made deterministic, inspectable, and
evaluatable before adding real LLM planning.

The demo runs a toy quant research task on synthetic price data, records every
workflow step, generates a research-style report, and applies a rule-based
evaluation rubric. It is designed for AI agent harness, LLM infrastructure, and
AI + quant reviewers who care about workflow design rather than black-box demos.

## Why this project exists

Modern research agents need more than a chat interface. They need task schemas,
tool boundaries, traces, reproducible inputs, evidence-preserving reports, and
evaluation logic. This project builds the minimal clean version of that loop in
a financial research setting without exposing private data or strategy alpha.

## What it demonstrates

- Agent workflow orchestration
- Tool-use tracing
- Task schema design
- Reproducible synthetic data generation
- Quant research taste and limitation awareness
- Deterministic evaluation rubric design
- GitHub-ready engineering structure
- Public presentation without private alpha or proprietary data

## Architecture

```text
task JSON
  -> schema validation
  -> synthetic price generation
  -> factor computation
  -> long-short backtest
  -> metrics artifact
  -> research report
  -> rule-based evaluation
  -> trace log
```

Core package modules live under `src/pengyi_harness/`:

- `task_schema.py`: task contract and validation
- `synthetic_data.py`: deterministic toy price data
- `factors.py`: simple momentum factor
- `backtest.py`: equal-weight long-short toy backtest
- `trace_logger.py`: JSON-serializable workflow trace
- `report_generator.py`: research-style Markdown report
- `evaluator.py`: deterministic rubric evaluator
- `agent_runner.py`: CLI workflow runner

## Quickstart

```bash
git clone https://github.com/pengpengyi92/pengyi-harness.git
cd pengyi-harness
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e .[dev]
python -m pengyi_harness.agent_runner --task examples/quant_research_task.json --output outputs
pytest
```

On Windows with the Python launcher:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -e .[dev]
py -m pengyi_harness.agent_runner --task examples/quant_research_task.json --output outputs
py -m pytest
```

## Example output

After running the CLI, `outputs/` contains:

```text
outputs/
|-- trace.json
|-- metrics.json
|-- report.md
`-- evaluation.json
```

The artifacts are intentionally human-readable. A reviewer can inspect what the
workflow did, which inputs were used, which metrics were produced, and how the
run was scored.

For presentation framing, see `docs/presentation_script.md`.

## Landing page

The static landing page lives in `website/index.html`. When GitHub Pages is
enabled for the repository root, the public page is:

```text
https://pengpengyi92.github.io/pengyi-harness/
```

## Harness design principles

- Deterministic first, LLM later
- Synthetic data only
- Clear task contracts
- Inspectable traces
- Explicit limitations
- No hidden strategy alpha
- No external APIs or credentials
- Rule-based evaluation before LLM-as-judge

## What this is not

This is not a live trading system, investment strategy, broker integration,
signal product, or source of investment advice. It does not use live market
data, private datasets, exchange connectivity, order placement, broker APIs, or
proprietary alpha. The toy momentum factor exists only to demonstrate harness
structure and evaluation flow.

## Roadmap

- Phase 0: deterministic harness MVP
- Phase 1: LLM planner integration
- Phase 2: multi-agent research workflow
- Phase 3: richer financial research benchmark tasks
- Phase 4: web UI and hosted demo
