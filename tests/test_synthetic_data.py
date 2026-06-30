from __future__ import annotations

from pandas.testing import assert_frame_equal

from pengyi_harness.synthetic_data import generate_toy_prices


def test_generated_price_shape_is_correct() -> None:
    prices = generate_toy_prices(num_assets=5, num_days=30, seed=7)
    assert prices.shape == (30, 5)


def test_all_prices_are_positive() -> None:
    prices = generate_toy_prices(num_assets=5, num_days=30, seed=7)
    assert (prices > 0).all().all()


def test_seed_is_deterministic() -> None:
    left = generate_toy_prices(num_assets=5, num_days=30, seed=7)
    right = generate_toy_prices(num_assets=5, num_days=30, seed=7)
    assert_frame_equal(left, right)
