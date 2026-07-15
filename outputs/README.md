# Outputs Directory

This directory contains reproducible generated artifacts from the validated local execution run.

Generated files:

- `monthly_no2_series.png`: full monthly mean NO2 series from January 2010 to December 2023
- `train_test_split.png`: training period and 2023 holdout split
- `sarima_forecast.png`: seasonal SARIMA forecast against actual 2023 monthly values
- `prophet_forecast.png`: tuned Prophet forecast against actual 2023 monthly values
- `model_comparison.png`: RMSE comparison across all validated models
- `model_metrics.csv`: canonical metric table for all validated models
- `execution_summary.json`: machine-readable execution summary with environment details and validation metadata

These outputs contain only aggregate metrics, figures, and execution metadata. No row-level source data is stored here.
