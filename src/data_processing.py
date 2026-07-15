"""Data loading and preparation helpers for the London NO2 project."""

from __future__ import annotations

import os
from pathlib import Path

import pandas as pd


DATA_FILENAME = "london_air_quality_2010_2023_top5_sites.csv"
REQUIRED_COLUMNS: tuple[str, ...] = ("datetime", "SiteName", "no2_level")
EXPECTED_SITE_NAMES: tuple[str, ...] = (
    "Camden - Bloomsbury",
    "Ealing - Hanger Lane Gyratory",
    "Kensington and Chelsea - North Ken",
    "Richmond Upon Thames - Barnes Wetlands",
    "Westminster - Marylebone Road",
)


def get_project_root() -> Path:
    """Return the repository root when called from the project or notebooks directory."""
    project_root = Path.cwd()
    if project_root.name == "notebooks":
        project_root = project_root.parent
    return project_root


def resolve_data_path(project_root: Path | None = None) -> Path:
    """Resolve the dataset path from an environment variable or the repository fallback."""
    if project_root is None:
        project_root = get_project_root()

    configured_path = os.environ.get("LONDON_NO2_DATA_PATH")
    if configured_path:
        return Path(configured_path)

    return project_root / "data" / DATA_FILENAME


def load_air_quality_csv(csv_path: str | Path) -> pd.DataFrame:
    """Load the London air-quality CSV from a user-supplied path."""
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(
            f"CSV file not found: {path}. Place the dataset locally and pass its path explicitly."
        )

    dataframe = pd.read_csv(path)
    if dataframe.empty:
        raise ValueError(f"The dataset is empty: {path}")

    return dataframe


def validate_required_columns(
    dataframe: pd.DataFrame, required_columns: tuple[str, ...] = REQUIRED_COLUMNS
) -> None:
    """Raise an informative error if required columns are missing."""
    missing_columns = [column for column in required_columns if column not in dataframe.columns]
    if missing_columns:
        raise ValueError(
            "The dataset is missing required columns: "
            + ", ".join(missing_columns)
        )


def prepare_hourly_no2_data(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Parse timestamps, drop invalid rows, keep non-missing NO2 values, and sort chronologically."""
    validate_required_columns(dataframe)

    prepared = dataframe.copy()
    prepared["datetime"] = pd.to_datetime(prepared["datetime"], errors="coerce")
    prepared = prepared.dropna(subset=["datetime", "no2_level"]).sort_values("datetime")

    if prepared.empty:
        raise ValueError("No valid NO2 observations remain after parsing dates and dropping missing values.")

    return prepared


def get_station_list(dataframe: pd.DataFrame) -> list[str]:
    """Return the sorted list of station names in the prepared dataset."""
    validate_required_columns(dataframe)
    site_names = sorted(dataframe["SiteName"].dropna().unique().tolist())
    if not site_names:
        raise ValueError("No station names were found in the dataset.")
    return site_names


def validate_expected_sites(dataframe: pd.DataFrame) -> list[str]:
    """Return sorted station names and raise if they differ from the expected five-site list."""
    site_names = get_station_list(dataframe)
    if tuple(site_names) != EXPECTED_SITE_NAMES:
        raise ValueError(
            "Unexpected station list. Expected "
            + ", ".join(EXPECTED_SITE_NAMES)
            + "; got "
            + ", ".join(site_names)
        )
    return site_names


def create_monthly_no2_series(dataframe: pd.DataFrame) -> pd.Series:
    """Aggregate to monthly mean NO2 across all available hourly readings."""
    prepared = prepare_hourly_no2_data(dataframe)

    monthly_series = (
        prepared.set_index("datetime")["no2_level"].resample("MS").mean().asfreq("MS")
    )

    if monthly_series.empty:
        raise ValueError("Monthly aggregation produced an empty series.")
    if monthly_series.isna().all():
        raise ValueError("Monthly aggregation produced only missing values.")

    return monthly_series.rename("no2_level")


def create_final_year_split(
    monthly_series: pd.Series, test_periods: int = 12
) -> tuple[pd.Series, pd.Series]:
    """Create the final 12-month time-based holdout split."""
    if not isinstance(monthly_series.index, pd.DatetimeIndex):
        raise TypeError("monthly_series must use a DatetimeIndex.")
    if monthly_series.empty:
        raise ValueError("monthly_series is empty.")
    if len(monthly_series) <= test_periods:
        raise ValueError(
            f"Insufficient monthly history: need more than {test_periods} observations, got {len(monthly_series)}."
        )

    train = monthly_series.iloc[:-test_periods].copy()
    test = monthly_series.iloc[-test_periods:].copy()

    if train.index.max() >= test.index.min():
        raise ValueError("Invalid date split: training data overlaps the test period.")
    if len(test) != test_periods:
        raise ValueError(f"Expected {test_periods} test periods, got {len(test)}.")

    return train, test
