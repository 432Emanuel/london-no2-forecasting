# London NO2 Forecasting

Forecasting a monthly aggregate London NO₂ (nitrogen dioxide, an air pollutant commonly associated with combustion and road traffic) series from 2010 to 2023 using five monitoring sites, with seasonal naive, SARIMA and Prophet comparisons on a 12-month 2023 holdout.

## At a Glance

| Item | Value |
|------|-------|
| Raw observations | 600,685 hourly records |
| Monitoring sites | 5 |
| Monthly observations | 168 |
| Training period | January 2010 – December 2022 |
| Test period | January – December 2023 |
| Best evaluated model | Seasonal SARIMA implemented with SARIMAX |
| Best RMSE | 3.950 |
| Seasonal naive RMSE | 6.509 |

## Headline Result

The seasonal SARIMA model achieved an RMSE of **3.950** on the 2023 holdout, compared with **6.509** for the seasonal naive baseline.

This result applies to:
* this aggregate five-site monthly NO₂ target
* this specific 12-month holdout (2023)
* this portfolio evaluation setting

![Model Comparison](outputs/model_comparison.png)

*All models evaluated on the same 12 monthly observations (January–December 2023).*

## Key Terms

* **NO₂** – nitrogen dioxide, an air pollutant commonly associated with combustion and road traffic
* **Holdout period** – the final portion of the timeline kept separate from model training and used for evaluation
* **Seasonal naive baseline** – predicts each month using the value from the same month one year earlier
* **RMSE** – an error metric that gives greater weight to larger forecast errors; lower is better
* **ARIMA** – a time-series model using autoregression, differencing and past forecast errors
* **SARIMA** – an ARIMA model extended with recurring seasonal structure
* **SARIMAX** – the statsmodels implementation class used here; no exogenous regressors are used in this project
* **Prophet** – a forecasting model designed around trend and seasonal components
* **Univariate** – the forecasts use only the historical NO₂ target series, without external predictors

## Overview

This repository candidate is a cleaned, public-safe reconstruction of a local bootcamp portfolio project focused on monthly NO2 forecasting. It narrows the scope to a single univariate time-series problem built from five selected London monitoring sites and preserves only the results that were supported by the audited canonical notebooks.

## Portfolio Relevance

The project demonstrates a complete time-series workflow: data preparation, target definition, time-based evaluation, baseline construction, classical statistical forecasting with statsmodels, and a Prophet comparison. It is intended as a portfolio case study rather than production evidence.

## Research Question

How well can a univariate monthly NO2 series, aggregated from five selected London monitoring sites, be forecast over the final 12 months of 2023 using simple baselines, SARIMA-style models implemented with `statsmodels` `SARIMAX`, and Prophet?

## Dataset Summary

- `600,685` hourly observations
- `168` monthly observations after aggregation
- January 2010 to December 2023 coverage
- five selected monitoring sites
- most likely derived from London Air Quality Network data published through LondonAir / ERG
- CSV file not included here because the exact acquisition and transformation path for this local artifact has not been fully reconstructed

## Monitoring Sites

- Camden - Bloomsbury
- Ealing - Hanger Lane Gyratory
- Kensington and Chelsea - North Ken
- Richmond Upon Thames - Barnes Wetlands
- Westminster - Marylebone Road

## Target Definition

The target is:

> Monthly mean NO2 across all available hourly readings from five selected London monitoring sites.

The implementation removes rows with missing `no2_level` values and then applies a direct monthly mean over all remaining hourly readings with `.resample("MS").mean()`.

This is not an equal-weight average of station-level monthly means, not a station-specific forecast, and not a model for every London location.

### Why Monthly Aggregation?

The hourly observations were deliberately aggregated to monthly frequency for this portfolio evaluation:

* The portfolio question focuses on medium-term trend and yearly seasonality rather than short-term forecasting
* Monthly aggregation reduces short-term hourly and daily noise, making seasonal patterns easier to identify
* A seasonal period of 12 is straightforward to model with monthly data
* The final holdout becomes a complete calendar year (2023), providing a clean seasonal cycle for evaluation
* Earlier daily experiments were less stable and are not part of the canonical public workflow

**Trade-offs:**
* Monthly aggregation removes short-term variation and cannot support hourly or daily operational forecasts
* It reduces the number of observations from 600,685 hourly records to 168 monthly observations
* It does not solve station-coverage differences—the five-site aggregate remains spatially limited

## Repository Structure

```text
london-no2-forecasting/
├── README.md
├── LICENSE_NOTICE.md
├── requirements.txt
├── .gitignore
├── data/
│   └── README.md
├── notebooks/
│   ├── 01_sarima_forecasting.ipynb
│   └── 02_prophet_comparison.ipynb
├── src/
│   ├── __init__.py
│   ├── data_processing.py
│   ├── evaluation.py
│   └── plotting.py
├── reports/
│   ├── audit-summary.md
│   ├── dataset-provenance-investigation.md
│   └── execution-validation-report.md
└── outputs/
    ├── README.md
    ├── model_metrics.csv
    └── *.png
```

## Methodology

The cleaned project focuses only on the canonical monthly workflow:

1. load the CSV from a local path
2. validate required columns
3. parse `datetime`
4. drop invalid timestamps
5. drop rows with missing `no2_level`
6. sort chronologically
7. aggregate to a monthly NO2 series
8. split the final 12 months as a holdout
9. compare baseline, SARIMA-style, and Prophet forecasts

## Time-Based Evaluation

- training period: `2010-01` to `2022-12`
- test period: `2023-01` to `2023-12`
- training months: `156`
- test months: `12`

The holdout is time-based and untouched during model fitting.

## Models Compared

- Last-value naive baseline
- Seasonal naive baseline
- ARIMA-style model implemented with `statsmodels` `SARIMAX`
- Seasonal SARIMA model implemented with `statsmodels` `SARIMAX`
- Default Prophet
- Tuned Prophet

No exogenous regressors are used.

## Results Table

| Model | MAE | RMSE | MAPE | R² |
|---|---:|---:|---:|---:|
| Last-value naive | 8.774 | 10.482 | 34.855% | -2.089 |
| Seasonal naive | 5.587 | 6.509 | 19.501% | -0.191 |
| ARIMA-style SARIMAX | 8.720 | 10.420 | 34.643% | -2.053 |
| Seasonal SARIMA via SARIMAX | 3.561 | 3.950 | 12.130% | 0.561 |
| Default Prophet | 5.186 | 5.943 | 17.054% | 0.007 |
| Tuned Prophet | 4.618 | 5.069 | 15.513% | 0.278 |

## Main Result

After local re-execution on `2026-07-15`, the seasonal SARIMA model implemented with `SARIMAX` remained the strongest model on the 2023 holdout with `RMSE 3.950`, versus `RMSE 6.509` for the seasonal naive baseline and `RMSE 5.069` for the tuned Prophet comparison.

## Visual Outputs

Reproducible figures and aggregate outputs are available in `outputs/`:

- [monthly_no2_series.png](outputs/monthly_no2_series.png)
- [train_test_split.png](outputs/train_test_split.png)
- [sarima_forecast.png](outputs/sarima_forecast.png)
- [prophet_forecast.png](outputs/prophet_forecast.png)
- [model_comparison.png](outputs/model_comparison.png)
- [model_metrics.csv](outputs/model_metrics.csv)

## How To Run

1. Create a Python environment and install the packages in [requirements.txt](requirements.txt).
2. Obtain the CSV locally and review [data/README.md](data/README.md).
3. Set `LONDON_NO2_DATA_PATH` to the local CSV path or place the file in `data/` under the expected filename.
4. Run the notebooks from the repository root.

Example:

```bash
export LONDON_NO2_DATA_PATH="/absolute/path/to/london_air_quality_2010_2023_top5_sites.csv"
jupyter nbconvert --to notebook --execute --inplace notebooks/01_sarima_forecasting.ipynb
jupyter nbconvert --to notebook --execute --inplace notebooks/02_prophet_comparison.ipynb
```

Validated local execution environment:

- execution date: `2026-07-15`
- environment: `ml-env`
- Python: `3.11.11` (recommended: Python 3.11; other versions have not been tested)
- pandas: `3.0.1`
- numpy: `2.4.2`
- matplotlib: `3.10.8`
- statsmodels: `0.14.6`
- scikit-learn: `1.8.0`
- prophet: `1.3.0`
- nbconvert: `7.17.0`
- nbclient: `0.10.4`

## Data Access

The expected filename is `london_air_quality_2010_2023_top5_sites.csv`, but the file is intentionally not included here.

Current provenance assessment:

- the underlying monitoring data are very likely from LondonAir / ERG
- source-side Open Government Licence evidence was found
- attribution would be required for documented reuse
- the exact local CSV used in the source project is still being treated cautiously because its precise extraction path is not fully documented

Until that reconstruction is complete, this repository candidate should rely on local access instructions or a future rebuild script rather than shipping the CSV itself.

## Limitations

- the exact acquisition path for the local CSV is not fully documented
- the project is univariate
- no exogenous regressors are used
- the holdout contains only 12 monthly observations
- the aggregate series does not represent every London location
- the repository candidate is not presented as production-ready

## Responsible Interpretation

Results should be interpreted as a portfolio evaluation of a monthly aggregate five-site NO2 forecasting problem. They should not be read as evidence of production readiness, causal inference, or complete London-wide air-quality coverage.

## Next Steps

- document a reproducible public-safe data acquisition path
- consider converting the notebook workflow into scripts or tests
- document any future model selection choices more explicitly

## Acknowledgements

This repository candidate is based on a cleaned subset of a local bootcamp project and its audit report. Only the material needed for the public-safe monthly forecasting story has been retained here.
