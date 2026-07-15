# Execution Validation Report

Execution date: `2026-07-15`

## 1. Execution Summary

Both clean notebooks executed successfully against the original local CSV without copying that CSV into the repository. The preprocessing counts matched the expected monthly workflow exactly, the previously published headline metrics reproduced within tolerance, and the missing ARIMA-style `SARIMAX` metric row was recovered.

Validation verdict: pass for local reproducibility, with continuing publication caution around dataset redistribution.

## 2. Environment

- environment name: `ml-env`
- Python: `3.11.11`
- pandas: `3.0.1`
- numpy: `2.4.2`
- matplotlib: `3.10.8`
- statsmodels: `0.14.6`
- scikit-learn: `1.8.0`
- prophet: `1.3.0`
- jupyterlab: `4.5.3`
- nbconvert: `7.17.0`
- nbclient: `0.10.4`
- packages installed during this task: none

Platform notes:

- an existing conda environment was reused
- no global packages were installed
- notebook execution used `jupyter nbconvert --execute --inplace`

## 3. Data Input Method

The repository now supports a safe path override through `LONDON_NO2_DATA_PATH`.

Execution used:

- environment variable: `LONDON_NO2_DATA_PATH`
- saved notebook fallback: `data/london_air_quality_2010_2023_top5_sites.csv`

The absolute local CSV path existed only in the executing shell environment and was not saved into repository files or notebook outputs.

## 4. Preprocessing Verification

Verified values:

- raw rows: `600,685`
- columns: `14`
- unique sites: `5`
- valid non-missing NO2 rows: `573,715`
- monthly observations: `168`
- monthly range: `2010-01-01` to `2023-12-01`

Verified stations:

- `Camden - Bloomsbury`
- `Ealing - Hanger Lane Gyratory`
- `Kensington and Chelsea - North Ken`
- `Richmond Upon Thames - Barnes Wetlands`
- `Westminster - Marylebone Road`

Verified target:

> Monthly mean NO2 across all available hourly readings from five selected London monitoring sites.

## 5. Train/Test Split Verification

- train observations: `156`
- test observations: `12`
- train range: `2010-01-01` to `2022-12-01`
- test range: `2023-01-01` to `2023-12-01`

The same monthly target and the same final-year holdout were used in both notebooks.

## 6. SARIMA Notebook Execution

Notebook:

- `notebooks/01_sarima_forecasting.ipynb`

Validated models:

- last-value naive
- seasonal naive
- ARIMA-style `SARIMAX`: `order=(1, 1, 1)`, `seasonal_order=(0, 0, 0, 0)`
- seasonal SARIMA via `SARIMAX`: `order=(1, 1, 1)`, `seasonal_order=(1, 1, 1, 12)`

Fit details:

- ARIMA-style `SARIMAX`: converged, `12` iterations, `AIC 962.489`, forecast length `12`
- seasonal SARIMA via `SARIMAX`: converged, `14` iterations, `AIC 779.325`, forecast length `12`

Residual summary for seasonal SARIMA:

- mean: `1.489`
- std: `3.821`
- min: `-5.037`
- max: `6.859`

## 7. Prophet Notebook Execution

Notebook:

- `notebooks/02_prophet_comparison.ipynb`

Validated models:

- default Prophet with yearly seasonality only
- tuned Prophet with `changepoint_prior_scale=0.1` and `seasonality_prior_scale=5.0`

Configuration checks:

- weekly seasonality disabled
- daily seasonality disabled
- no regressors
- forecast periods: `12`
- same train/test split as the SARIMA notebook

## 8. Reproduced Metrics

| Model | MAE | RMSE | MAPE | R² |
|---|---:|---:|---:|---:|
| Last-value naive | 8.774203 | 10.481960 | 34.855090% | -2.089289 |
| Seasonal naive | 5.586825 | 6.508915 | 19.501406% | -0.191216 |
| ARIMA-style SARIMAX | 8.720060 | 10.419942 | 34.643245% | -2.052840 |
| Seasonal SARIMA via SARIMAX | 3.560904 | 3.950133 | 12.129502% | 0.561270 |
| Default Prophet | 5.185571 | 5.943036 | 17.053769% | 0.006906 |
| Tuned Prophet | 4.618134 | 5.068526 | 15.513389% | 0.277668 |

Canonical metric CSV:

- `outputs/model_metrics.csv`

## 9. Comparison With Previously Saved Metrics

Tolerance used:

- MAE and RMSE: `±0.005`
- MAPE: `±0.05` percentage points
- R²: `±0.005`

RMSE comparison:

| Model | Previous RMSE | Reproduced RMSE | Difference | Within tolerance |
|---|---:|---:|---:|---|
| Last-value naive | 10.482 | 10.481960 | -0.000040 | yes |
| Seasonal naive | 6.509 | 6.508915 | -0.000085 | yes |
| ARIMA-style SARIMAX | not retained | 10.419942 | not applicable | not applicable |
| Seasonal SARIMA via SARIMAX | 3.950 | 3.950133 | 0.000133 | yes |
| Default Prophet | 5.943 | 5.943036 | 0.000036 | yes |
| Tuned Prophet | 5.069 | 5.068526 | -0.000474 | yes |

Observations:

- all previously published headline values reproduced within tolerance
- the missing ARIMA-style metric row has now been recovered
- no discrepancy investigation was required beyond confirming consistent indexing and shared preprocessing

## 10. Warnings and Convergence Status

Observed behavior:

- no `statsmodels` fit warnings were emitted in the validated execution run
- both `SARIMAX` fits converged
- Prophet produced no Python warnings during the validated execution run
- `cmdstanpy` emitted informational start/finish lines during notebook execution; these were treated as non-failure runtime messages rather than model warnings
- an irrelevant `tqdm` notebook-environment warning was suppressed in the saved Prophet notebook because it exposed environment internals and was unrelated to model behavior

## 11. Generated Outputs

- `outputs/monthly_no2_series.png`
- `outputs/train_test_split.png`
- `outputs/sarima_forecast.png`
- `outputs/prophet_forecast.png`
- `outputs/model_comparison.png`
- `outputs/model_metrics.csv`
- `outputs/execution_summary.json`

These outputs contain figures, aggregate metrics, and execution metadata only.

## 12. Notebook Hygiene Checks

Checks completed:

- notebook JSON validity verified
- execution order is sequential and complete
- no absolute local CSV path saved in notebook source
- no username-specific path remained in saved notebook outputs
- no installation logs were retained in saved notebooks
- non-essential environment-specific warning output was removed or suppressed

Residual note:

- the Prophet notebook may still emit `cmdstanpy` INFO lines during future local runs depending on the runtime stack, but those lines are not treated as model warnings

## 13. README Changes

README updates made:

- replaced stale pre-execution language with validated execution details
- updated the canonical results table with the recovered ARIMA-style metric row
- linked generated figures and `model_metrics.csv`
- documented the verified execution environment
- documented the `LONDON_NO2_DATA_PATH` execution mechanism

## 14. Requirements Changes

`requirements.txt` was updated to reflect the validated environment:

- `pandas==3.0.1`
- `numpy==2.4.2`
- `matplotlib==3.10.8`
- `statsmodels==0.14.6`
- `scikit-learn==1.8.0`
- `prophet==1.3.0`
- `jupyterlab==4.5.3`
- `nbconvert==7.17.0`
- `nbclient==0.10.4`

## 15. Remaining Reproducibility Risks

- the repository still does not ship the CSV because the exact acquisition and transformation chain for this local artifact remains incompletely documented
- model metrics could drift if rerun in materially different package versions
- notebook-style projects remain more fragile than script-plus-test workflows

## 16. Final Validation Verdict

Verdict: validated for local reproducible execution.

The clean repository candidate now has executed notebooks, verified preprocessing counts, reproduced metrics, generated publication-safe outputs, and updated documentation. It is suitable for manual publication review, but not yet for public release with data, because the CSV provenance and redistribution position for this exact local artifact remains intentionally conservative.
