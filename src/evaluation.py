"""Evaluation helpers for forecast comparisons."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_absolute_percentage_error, r2_score


def check_index_alignment(actual: pd.Series, predicted: pd.Series) -> None:
    """Require actual and predicted series to share the same index."""
    if not actual.index.equals(predicted.index):
        raise ValueError("Actual and predicted series must have identical indexes.")


def mean_absolute_error_score(actual: pd.Series, predicted: pd.Series) -> float:
    """Return MAE for aligned forecast series."""
    check_index_alignment(actual, predicted)
    return float(mean_absolute_error(actual, predicted))


def root_mean_squared_error_score(actual: pd.Series, predicted: pd.Series) -> float:
    """Return RMSE for aligned forecast series."""
    check_index_alignment(actual, predicted)
    errors = np.asarray(actual, dtype=float) - np.asarray(predicted, dtype=float)
    return float(np.sqrt(np.mean(errors**2)))


def mean_absolute_percentage_error_score(actual: pd.Series, predicted: pd.Series) -> float:
    """Return MAPE in percent, or NaN if actual values contain zeros."""
    check_index_alignment(actual, predicted)
    if (pd.Series(actual) == 0).any():
        return float("nan")
    return float(mean_absolute_percentage_error(actual, predicted) * 100)


def r2_score_value(actual: pd.Series, predicted: pd.Series) -> float:
    """Return R-squared for aligned forecast series."""
    check_index_alignment(actual, predicted)
    return float(r2_score(actual, predicted))


def compute_forecast_metrics(
    actual: pd.Series, predicted: pd.Series, model_name: str
) -> dict[str, str | float]:
    """Return a consistent metric dictionary for one forecast."""
    return {
        "model": model_name,
        "MAE": mean_absolute_error_score(actual, predicted),
        "RMSE": root_mean_squared_error_score(actual, predicted),
        "MAPE_%": mean_absolute_percentage_error_score(actual, predicted),
        "R2": r2_score_value(actual, predicted),
    }


def metrics_frame(metric_rows: list[dict[str, str | float]]) -> pd.DataFrame:
    """Return a DataFrame from metric dictionaries."""
    return pd.DataFrame(metric_rows)
