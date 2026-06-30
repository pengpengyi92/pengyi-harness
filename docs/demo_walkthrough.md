# Demo Walkthrough

Run the deterministic harness:

```bash
python -m pengyi_harness.agent_runner --task examples/quant_research_task.json --output outputs
```

Optional parameters:

```bash
python -m pengyi_harness.agent_runner \
  --task examples/quant_research_task.json \
  --output outputs \
  --seed 42 \
  --num-assets 20 \
  --num-days 252 \
  --lookback 20
```

## Generated Artifacts

### trace.json

Records the workflow steps, status, input summaries, output summaries, and run
metadata.

### metrics.json

Contains annualized return, annualized volatility, Sharpe ratio, max drawdown,
hit rate, and number of evaluated periods.

### report.md

Provides a research-style narrative with setup, factor definition, simulation
results, interpretation, limitations, and next steps.

### evaluation.json

Applies a deterministic rubric across task understanding, reproducibility,
tool-use correctness, financial reasoning, limitation awareness, report clarity,
and next-step usefulness.
