from __future__ import annotations

import math
from typing import Any

import numpy as np
import pandas as pd


REQUIRED_METRIC_KEYS = {
    "annualized_return",
    "annualized_volatility",
    "sharpe",
    "max_drawdown",
    "hit_rate",
    "num_periods",
}


def _max_drawdown(returns: pd.Series) -> float:
    if returns.empty:
        return 0.0
    equity = (1.0 + returns).cumprod()
    running_peak = equity.cummax()
    drawdown = equity / running_peak - 1.0
    return float(drawdown.min())


def _safe_sharpe(mean_return: float, volatility: float) -> float:
    if not math.isfinite(volatility) or volatility <= 0:
        return 0.0
    return float(mean_return / volatility)


def run_long_short_backtest(
    prices: pd.DataFrame,
    factor: pd.DataFrame,
    top_quantile: float = 0.2,
    bottom_quantile: float = 0.2,
) -> dict[str, float | int]:
    """Run a toy top-minus-bottom equal-weight backtest."""

    _validate_inputs(prices, factor, top_quantile, bottom_quantile)
    next_day_returns = prices.pct_change().shift(-1)
    portfolio_returns: list[float] = []

    for date in factor.index[:-1]:
        factor_row = factor.loc[date].dropna()
        returns_row = next_day_returns.loc[date].dropna()
        common_assets = factor_row.index.intersection(returns_row.index)
        if len(common_assets) < 2:
            continue

        ranked = factor_row.loc[common_assets].sort_values()
        bucket_size = max(1, int(np.floor(len(ranked) * min(top_quantile, bottom_quantile))))
        if bucket_size * 2 > len(ranked):
            bucket_size = len(ranked) // 2
        if bucket_size == 0:
            continue

        short_assets = ranked.index[:bucket_size]
        long_assets = ranked.index[-bucket_size:]
        long_return = returns_row.loc[long_assets].mean()
        short_return = returns_row.loc[short_assets].mean()
        daily_return = float(long_return - short_return)
        if math.isfinite(daily_return):
            portfolio_returns.append(daily_return)

    returns = pd.Series(portfolio_returns, dtype="float64")
    if returns.empty:
        return {
            "annualized_return": 0.0,
            "annualized_volatility": 0.0,
            "sharpe": 0.0,
            "max_drawdown": 0.0,
            "hit_rate": 0.0,
            "num_periods": 0,
        }

    annualized_return = float(returns.mean() * 252.0)
    annualized_volatility = float(returns.std(ddof=0) * np.sqrt(252.0))
    sharpe = _safe_sharpe(annualized_return, annualized_volatility)

    return {
        "annualized_return": annualized_return,
        "annualized_volatility": annualized_volatility,
        "sharpe": sharpe,
        "max_drawdown": _max_drawdown(returns),
        "hit_rate": float((returns > 0).mean()),
        "num_periods": int(len(returns)),
    }


def _validate_inputs(
    prices: pd.DataFrame,
    factor: pd.DataFrame,
    top_quantile: float,
    bottom_quantile: float,
) -> None:
    if not isinstance(prices, pd.DataFrame) or not isinstance(factor, pd.DataFrame):
        raise TypeError("prices and factor must be pandas DataFrames.")
    if prices.empty or factor.empty:
        raise ValueError("prices and factor must not be empty.")
    if prices.shape != factor.shape:
        raise ValueError("prices and factor must have the same shape.")
    if not prices.index.equals(factor.index) or not prices.columns.equals(factor.columns):
        raise ValueError("prices and factor must have matching index and columns.")
    if not 0 < top_quantile <= 0.5:
        raise ValueError("top_quantile must be in (0, 0.5].")
    if not 0 < bottom_quantile <= 0.5:
        raise ValueError("bottom_quantile must be in (0, 0.5].")
