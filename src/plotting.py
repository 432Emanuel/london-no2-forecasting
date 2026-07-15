"""Plotting helpers for the London NO2 forecasting project."""

from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd


def plot_monthly_series(series: pd.Series):
    """Plot the full monthly NO2 series."""
    figure, axis = plt.subplots(figsize=(12, 5))
    axis.plot(series.index, series.values)
    axis.set_title("Monthly Mean NO2 Series")
    axis.set_xlabel("Date")
    axis.set_ylabel("NO2 (ug/m3)")
    figure.tight_layout()
    return figure, axis


def plot_train_test_split(train: pd.Series, test: pd.Series):
    """Plot the train/test split."""
    figure, axis = plt.subplots(figsize=(12, 5))
    axis.plot(train.index, train.values, label="Train")
    axis.plot(test.index, test.values, label="Test")
    axis.set_title("Train/Test Split")
    axis.set_xlabel("Date")
    axis.set_ylabel("NO2 (ug/m3)")
    axis.legend()
    figure.tight_layout()
    return figure, axis


def plot_actual_vs_forecast(actual: pd.Series, predicted: pd.Series, title: str):
    """Plot actual values against a forecast."""
    figure, axis = plt.subplots(figsize=(12, 5))
    axis.plot(actual.index, actual.values, label="Actual")
    axis.plot(predicted.index, predicted.values, label="Forecast")
    axis.set_title(title)
    axis.set_xlabel("Date")
    axis.set_ylabel("NO2 (ug/m3)")
    axis.legend()
    figure.tight_layout()
    return figure, axis


def plot_model_comparison(metrics: pd.DataFrame, value_column: str = "RMSE"):
    """Plot a simple model comparison bar chart."""
    figure, axis = plt.subplots(figsize=(10, 5))
    axis.bar(metrics["model"], metrics[value_column])
    axis.set_title(f"Model Comparison by {value_column}")
    axis.set_xlabel("Model")
    axis.set_ylabel(value_column)
    axis.tick_params(axis="x", rotation=45)
    figure.tight_layout()
    return figure, axis
