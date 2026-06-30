from __future__ import annotations

from pengyi_harness.factors import compute_momentum
from pengyi_harness.synthetic_data import generate_toy_prices


def test_momentum_shape_equals_prices_shape() -> None:
    prices = generate_toy_prices(num_assets=5, num_days=40)
    momentum = compute_momentum(prices, lookback=10)
    assert momentum.shape == prices.shape


def test_early_lookback_rows_are_nan() -> None:
    prices = generate_toy_prices(num_assets=5, num_days=40)
    momentum = compute_momentum(prices, lookback=10)
    assert momentum.iloc[:10].isna().all().all()


def test_later_rows_contain_values() -> None:
    prices = generate_toy_prices(num_assets=5, num_days=40)
    momentum = compute_momentum(prices, lookback=10)
    assert momentum.iloc[10:].notna().any().any()
