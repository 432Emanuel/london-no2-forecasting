# Audit Summary

This repository candidate is based on the audited local project and keeps only the monthly forecasting scope that is supportable from the strongest saved notebooks.

## Canonical Source Notebooks

- `Notebooks/test/london_air_quality_sarimax_forecast.ipynb`
- `Notebooks/test/london_air_quality_prophet_forecast.ipynb`

## Verified Dataset Facts

- exact row count: `600,685`
- exact station count: `5`
- exact station names:
  - `Camden - Bloomsbury`
  - `Ealing - Hanger Lane Gyratory`
  - `Kensington and Chelsea - North Ken`
  - `Richmond Upon Thames - Barnes Wetlands`
  - `Westminster - Marylebone Road`
- raw time coverage: January 2010 to December 2023
- monthly series length: `168` observations

## Canonical Target Definition

The project target is:

> Monthly mean NO2 across all available hourly readings from five selected London monitoring sites.

This is not:

- an equal-weight average of station-level monthly means
- a station-specific forecast
- a forecast for every London location

## Holdout Definition

- training period: `2010-01` to `2022-12`
- test period: `2023-01` to `2023-12`
- training months: `156`
- test months: `12`

## Key Saved Metrics

- last-value naive: `MAE 8.774`, `RMSE 10.482`, `MAPE 34.855%`, `R² -2.089`
- seasonal naive: `MAE 5.587`, `RMSE 6.509`, `MAPE 19.501%`, `R² -0.191`
- seasonal SARIMA via SARIMAX: `MAE 3.561`, `RMSE 3.950`, `MAPE 12.130%`, `R² 0.561`
- default Prophet: `MAE 5.186`, `RMSE 5.943`, `MAPE 17.054%`, `R² 0.007`
- tuned Prophet: `MAE 4.618`, `RMSE 5.069`, `MAPE 15.513%`, `R² 0.278`

## Contradictory Older Results

Older mixed daily/monthly notebooks report lower monthly RMSE values around `3.77` to `3.79`, but those values are not used here because:

- they come from less coherent notebooks
- daily and monthly experiments are mixed in the same files
- warnings and alternative modelling paths are present
- the public-safe project should be anchored to the clearest canonical saved workflow, not the lowest isolated metric

## Publication Blockers

- dataset provenance is not documented
- redistribution rights for the CSV are not verified
- the original directory mixes teaching material with project work
- some original notebooks contain absolute local paths or environment-specific outputs
- the holdout contains only 12 monthly observations

## Why the Lower Older RMSE Values Are Not Used

The older lower RMSE values are not promoted because the cleaned repository candidate is intentionally tied to the clearest, most defensible saved workflow. The goal is coherence and auditability, not cherry-picking the lowest historical number from mixed experiments.
