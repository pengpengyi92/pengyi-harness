from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from pengyi_harness.backtest import run_long_short_backtest
from pengyi_harness.evaluator import evaluate_run, save_evaluation
from pengyi_harness.factors import compute_momentum
from pengyi_harness.report_generator import generate_report, save_report
from pengyi_harness.synthetic_data import generate_toy_prices
from pengyi_harness.task_schema import TaskSchema
from pengyi_harness.trace_logger import TraceLogger


def run_workflow(
    task_path: str | Path,
    output_dir: str | Path,
    seed: int = 42,
    num_assets: int = 20,
    num_days: int = 252,
    lookback: int = 20,
) -> dict[str, Path]:
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    trace = TraceLogger()

    task = TaskSchema.from_json(task_path)
    trace.log_step(
        "load_and_validate_task",
        inputs_summary=f"task_path={task_path}",
        outputs_summary=f"task_id={task.task_id}",
    )

    prices = generate_toy_prices(num_assets=num_assets, num_days=num_days, seed=seed)
    trace.log_step(
        "generate_synthetic_prices",
        inputs_summary=f"num_assets={num_assets}, num_days={num_days}, seed={seed}",
        outputs_summary=f"shape={prices.shape}",
    )

    factor = compute_momentum(prices, lookback=lookback)
    trace.log_step(
        "compute_momentum_factor",
        inputs_summary=f"lookback={lookback}",
        outputs_summary=f"shape={factor.shape}, non_null={int(factor.count().sum())}",
    )

    metrics = run_long_short_backtest(prices, factor)
    trace.log_step(
        "run_long_short_backtest",
        inputs_summary="top_quantile=0.2, bottom_quantile=0.2",
        outputs_summary=f"num_periods={metrics['num_periods']}, sharpe={metrics['sharpe']:.6f}",
    )

    metrics_path = output_path / "metrics.json"
    _save_json(metrics, metrics_path)
    trace.log_step(
        "save_metrics",
        inputs_summary="metrics dictionary",
        outputs_summary=str(metrics_path),
    )

    report = generate_report(task, metrics)
    report_path = output_path / "report.md"
    save_report(report, report_path)
    trace.log_step(
        "generate_and_save_report",
        inputs_summary="task and metrics",
        outputs_summary=str(report_path),
    )

    evaluation = evaluate_run(task, metrics, trace.to_dict())
    evaluation_path = output_path / "evaluation.json"
    save_evaluation(evaluation, evaluation_path)
    trace.log_step(
        "evaluate_and_save_run",
        inputs_summary="task, metrics, trace",
        outputs_summary=str(evaluation_path),
    )

    trace_path = output_path / "trace.json"
    trace.save(trace_path)

    return {
        "trace": trace_path,
        "metrics": metrics_path,
        "report": report_path,
        "evaluation": evaluation_path,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the Pengyi Harness demo workflow.")
    parser.add_argument("--task", required=True, help="Path to task JSON.")
    parser.add_argument("--output", required=True, help="Output directory.")
    parser.add_argument("--seed", type=int, default=42, help="Synthetic data seed.")
    parser.add_argument("--num-assets", type=int, default=20, help="Number of synthetic assets.")
    parser.add_argument("--num-days", type=int, default=252, help="Number of business days.")
    parser.add_argument("--lookback", type=int, default=20, help="Momentum lookback window.")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    artifacts = run_workflow(
        task_path=args.task,
        output_dir=args.output,
        seed=args.seed,
        num_assets=args.num_assets,
        num_days=args.num_days,
        lookback=args.lookback,
    )
    print("Generated artifacts:")
    for name, path in artifacts.items():
        print(f"- {name}: {path}")


def _save_json(data: dict[str, Any], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
