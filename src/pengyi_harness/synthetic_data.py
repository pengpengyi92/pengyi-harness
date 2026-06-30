from __future__ import annotations

import numpy as np
import pandas as pd


def generate_toy_prices(
    num_assets: int = 20,
    num_days: int = 252,
    seed: int = 42,
) -> pd.DataFrame:
    """Generate deterministic positive synthetic prices via geometric returns."""

    if num_assets <= 0:
        raise ValueError("num_assets must be positive.")
    if num_days <= 1:
        raise ValueError("num_days must be greater than 1.")

    rng = np.random.default_rng(seed)
    columns = [f"ASSET_{i:03d}" for i in range(num_assets)]
    dates = pd.bdate_range(end=pd.Timestamp("2024-12-31"), periods=num_days)

    asset_drifts = rng.normal(loc=0.00015, scale=0.00005, size=num_assets)
    asset_vols = rng.uniform(0.008, 0.018, size=num_assets)
    log_returns = rng.normal(
        loc=asset_drifts,
        scale=asset_vols,
        size=(num_days, num_assets),
    )
    prices = 100.0 * np.exp(np.cumsum(log_returns, axis=0))
    return pd.DataFrame(prices, index=dates, columns=columns)
