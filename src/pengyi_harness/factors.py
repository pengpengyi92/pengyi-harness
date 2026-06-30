from __future__ import annotations

import pandas as pd


def compute_momentum(prices: pd.DataFrame, lookback: int = 20) -> pd.DataFrame:
    """Compute simple price momentum."""

    if not isinstance(prices, pd.DataFrame):
        raise TypeError("prices must be a pandas DataFrame.")
    if prices.empty:
        raise ValueError("prices must not be empty.")
    if lookback <= 0:
        raise ValueError("lookback must be positive.")

    return prices / prices.shift(lookback) - 1.0
