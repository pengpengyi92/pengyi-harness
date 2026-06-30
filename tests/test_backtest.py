from __future__ import annotations

import math

from pengyi_harness.backtest import REQUIRED_METRIC_KEYS, run_long_short_backtest
from pengyi_harness.factors import compute_momentum
from pengyi_harness.synthetic_data import generate_toy_prices


def test_backtest_metrics_contain_required_keys() -> None:
    prices = generate_toy_prices(num_assets=20, num_days=252)
    factor = compute_momentum(prices, lookback=20)
    metrics = run_long_short_backtest(prices, factor)
    assert REQUIRED_METRIC_KEYS.issubset(metrics)


def test_backtest_num_periods_positive() -> None:
    prices = generate_toy_prices(num_assets=20, num_days=252)
    factor = compute_momentum(prices, lookback=20)
    metrics = run_long_short_backtest(prices, factor)
    assert metrics["num_periods"] > 0


def test_sharpe_is_numeric() -> None:
    prices = generate_toy_prices(num_assets=20, num_days=252)
    factor = compute_momentum(prices, lookback=20)
    metrics = run_long_short_backtest(prices, factor)
    assert isinstance(metrics["sharpe"], float)
    assert math.isfinite(metrics["sharpe"])
