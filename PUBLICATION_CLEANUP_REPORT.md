# Publication Cleanup Report

## Scope

This report documents the clean public-safe repository candidate created from the audited local London NO2 forecasting project.

The original source directory was treated as read-only:

- `13_Time_Series/`

No Git repository was initialized, no source notebooks were overwritten, and no raw CSV was copied into the new repository candidate.

## Destination

- `london-no2-forecasting/`

## Files Created

- `.gitignore`
- `LICENSE_NOTICE.md`
- `README.md`
- `PUBLICATION_CLEANUP_REPORT.md`
- `requirements.txt`
- `data/README.md`
- `notebooks/01_sarima_forecasting.ipynb`
- `notebooks/02_prophet_comparison.ipynb`
- `outputs/README.md`
- `reports/audit-summary.md`
- `reports/dataset-provenance-investigation.md`
- `reports/execution-validation-report.md`
- `src/__init__.py`
- `src/data_processing.py`
- `src/evaluation.py`
- `src/plotting.py`

## Transformations Made

- created a separate repository candidate with only project-relevant files
- excluded unrelated bootcamp teaching materials
- excluded the raw CSV because provenance and redistribution rights remain unverified
- wrote a public README with narrower, audit-supported claims
- created reusable source modules for data processing, evaluation, and plotting
- rebuilt both notebooks from scratch
- added an environment-variable data-path mechanism so local execution does not require a saved absolute path
- re-executed both clean notebooks locally against the original external CSV without copying it into the repository
- removed absolute local paths and user-specific environment details from the new repository candidate
- summarized the original audit in a shorter project-facing report
- added a license notice instead of selecting a software license prematurely
- generated publication-safe figures and an aggregate metrics CSV under `outputs/`

## Claims Used In README

- the project forecasts a monthly aggregate London NO2 series from 2010 to 2023 using five monitoring sites
- the source project contains `600,685` hourly observations
- the final monthly series contains `168` observations
- the final split uses `156` training months and `12` test months
- the target is monthly mean NO2 across all available hourly readings from five selected London monitoring sites
- the seasonal naive baseline achieved `RMSE 6.509`
- the ARIMA-style `SARIMAX` model achieved `RMSE 10.420`
- the seasonal SARIMA model implemented with `SARIMAX` achieved `RMSE 3.950`
- the tuned Prophet model achieved `RMSE 5.069`
- the project is univariate
- no exogenous regressors are used
- the dataset source and redistribution rights still require verification

## Unresolved Issues

- dataset provenance is now strongly attributed to LondonAir / ERG, but the exact local extraction path is still undocumented
- source-side licence evidence points to the Open Government Licence, but this exact local CSV is still not being treated as publication-ready data
- the ARIMA-style `SARIMAX` metric row has now been recovered through re-execution, but it remains materially weaker than the seasonal and tuned benchmark models
- the repository candidate should still be reviewed manually before any public publication
- any future rerun in a different software stack should be checked against the saved validation report and tolerance thresholds

## Checks Performed

- confirmed the destination directory did not already contain conflicting work
- verified that no raw CSV file was copied into the new repository candidate
- verified that no Git repository was initialized
- compiled the Python source modules successfully during validation
- verified notebook JSON validity
- executed both notebooks successfully in `ml-env`
- checked notebook metadata for user-specific kernel paths and removed them
- scanned the new repository candidate for absolute paths and user names
- checked that terminology stays within the monthly five-site scope
- kept daily and monthly results separate
- preserved only validated metric values after re-execution
- removed validation-generated `__pycache__` artifacts after checks
- verified generated outputs contain no row-level source data

## Notebook Execution Status

- `01_sarima_forecasting.ipynb`: executed successfully on `2026-07-15`
- `02_prophet_comparison.ipynb`: executed successfully on `2026-07-15`

Execution environment:

- environment: `ml-env`
- Python: `3.11.11`
- pandas: `3.0.1`
- numpy: `2.4.2`
- matplotlib: `3.10.8`
- statsmodels: `0.14.6`
- scikit-learn: `1.8.0`
- prophet: `1.3.0`
- nbconvert: `7.17.0`
- nbclient: `0.10.4`

Reproduced RMSE values:

- `Last-value naive`: `10.482`
- `Seasonal naive`: `6.509`
- `ARIMA-style SARIMAX`: `10.420`
- `Seasonal SARIMA via SARIMAX`: `3.950`
- `Default Prophet`: `5.943`
- `Tuned Prophet`: `5.069`

Generated output files:

- `outputs/monthly_no2_series.png`
- `outputs/train_test_split.png`
- `outputs/sarima_forecast.png`
- `outputs/prophet_forecast.png`
- `outputs/model_comparison.png`
- `outputs/model_metrics.csv`
- `outputs/execution_summary.json`

## Manual Review Readiness

Status: ready for manual review

This repository candidate is suitable for a manual publication review pass, but not yet for public release. The main remaining blocker is documenting a reproducible public-safe data-acquisition path from LondonAir / ERG for anyone who does not already possess the local CSV lawfully.

---

## Final Publication Corrections (2026-07-15)

Based on the final manual publication review (`reports/final-publication-review.md`), the following corrections were applied:

### 1. MIT Licence Added

* Created `LICENSE` file with standard MIT License text
* Copyright holder: Philipp-Emanuel Schetzior
* Licence scope clarified to apply only to original project code and documentation
* Source data, excluded CSV, and third-party materials explicitly excluded from MIT licence

### 2. LICENSE_NOTICE.md Updated

* Removed stale language about code licensing being undecided
* Clarified that project code and documentation are MIT-licensed
* Maintained careful separation between:
  * MIT-licensed code and documentation
  * Source data (likely OGL but not redistributed)
  * Generated outputs (produced by MIT-licensed code, source caveats apply)
  * Third-party materials (each covered by their own licences)

### 3. Python Compatibility Documented

* Updated `requirements.txt` with comment: "Validated with Python 3.11.11"
* Added recommendation: "Recommended: Python 3.11"
* Added note: "Other Python versions have not been tested"
* Updated README environment section to clarify Python version recommendation

### 4. README Top Section Improved

* Added NO₂ definition in opening sentence: "nitrogen dioxide, an air pollutant commonly associated with combustion and road traffic"
* Added "At a Glance" table with key statistics
* Added "Headline Result" section with RMSE comparison
* Embedded model comparison image with caption
* Improved first-screen scannability for recruiters

### 5. Key Terms Section Added

* Added concise definitions for:
  * NO₂
  * Holdout period
  * Seasonal naive baseline
  * RMSE
  * ARIMA
  * SARIMA
  * SARIMAX
  * Prophet
  * Univariate
* Each definition kept to one sentence

### 6. Monthly Aggregation Rationale Added

* Added dedicated subsection explaining why monthly frequency was selected
* Explained benefits (trend focus, noise reduction, seasonal modeling, complete year holdout)
* Documented trade-offs (loss of short-term variation, fewer observations, no hourly/daily support)
* Referenced earlier daily experiments that were less stable

### 7. CV Wording Guidance Documented

* Added note in `reports/final-publication-review.md` suggesting "prepared" as more precise than "cleaned"
* Clarified both are supportable but "prepared" better describes actual preprocessing
* No README changes required (repository already uses precise language)

### 8. Documentation Consistency Scan Completed

* Verified no stale statements about code licensing being undecided
* Verified no stale statements about Python version being unspecified
* Cross-checked metrics across README, CSV, and notebooks: all consistent
* Verified station names, data ranges, and methodology statements are aligned

### 9. Safety and Quality Checks Completed

* ✅ LICENSE contains standard MIT text
* ✅ Python source files compile without errors
* ✅ Notebooks remain valid JSON
* ✅ Notebook outputs are unchanged
* ✅ No raw CSV exists in the repository
* ✅ No absolute local paths in code (only in review report documentation)
* ✅ No usernames embedded
* ✅ No Git repository initialized
* ✅ README image links resolve
* ✅ All metric values remain unchanged
* ✅ No claims about exogenous variables
* ✅ No claims about full London coverage
* ✅ No claims about production readiness
* ✅ No review caveats removed

---

## Current Publication Readiness Status

**Status:** ready for final manual inspection before Git initialization

The repository now has:
* ✅ MIT licence for code and documentation
* ✅ Python 3.11.11 documented as validated version
* ✅ Improved README structure for recruiter scanning
* ✅ Technical terms defined for non-technical readers
* ✅ Monthly aggregation rationale explained
* ✅ All documentation consistent
* ✅ All safety checks passed

Remaining consideration:
* The exact acquisition and transformation path for the local CSV is not fully documented
* Publication without the source CSV is the recommended approach
* Future work could add a documented rebuild script from LondonAir/ERG

The repository is suitable for public GitHub release after final manual inspection, with the understanding that the CSV itself is not included and users must obtain source data independently.
