# Final Publication Review: London NO₂ Forecasting Repository

**Review Date:** 2026-07-15  
**Repository:** `/Users/omnipotato/Documents/Bootcamp/13_Time_Series/london-no2-forecasting`  
**Review Scope:** Complete manual publication review from recruiter, technical interviewer, and GitHub maintainer perspectives  
**Review Method:** Static file analysis only - no modifications made during review

---

## 1. Executive Verdict

**Final Verdict:** `ready after minor corrections`

**Summary:** This is a well-structured portfolio project that demonstrates time-series forecasting competence. The repository has been thoughtfully cleaned, audited, and documented. The main weaknesses are in README narrative structure for non-technical audiences and some minor terminology/documentation improvements that would strengthen the presentation.

**Issue Counts:**
- **Blockers:** 0
- **Important:** 4
- **Minor:** 8
- **Optional:** 7

**Top 5 Findings:**
1. README lacks a quick-scan visual hook in the opening section (minor)
2. "NO₂" appears without definition in the first paragraph - may confuse non-technical recruiters (minor)
3. Results table appears before the research question in document flow (minor)
4. The explanation of why monthly aggregation is used could be more prominent (important)
5. Some technical terms (RMSE, R², SARIMAX) are used before being defined (minor)

---

## 2. Recruiter Review

### 2.1 First Screen Assessment

**Question:** Can a non-technical recruiter understand what this project does in ~30 seconds?

**Assessment:** Partially successful

**What Works:**
- The opening paragraph clearly states the project scope (monthly London NO₂ forecasting)
- The dataset coverage is explicit (2010-2023, five sites, 168 monthly observations)
- The models compared are listed (seasonal naive, SARIMA, Prophet)
- The main result is clearly stated (RMSE 3.950 vs seasonal naive 6.509)
- Skills demonstrated are clear (time-series workflow, data preparation, evaluation)

**What Could Be Improved:**
- NO₂ appears without definition - a non-technical recruiter may not know what this is
- The results table is good but appears later in the document
- No badge or visual indicator of project status at the top
- The "Portfolio Relevance" section could be more prominent

**Severity:** Minor

### 2.2 Project Framing

**Assessment:** The project is framed as a portfolio case study rather than a bootcamp exercise. This is good.

**Evidence:**
- README states it's "intended as a portfolio case study rather than production evidence"
- Clear research question is articulated
- Methodology is explained systematically
- Limitations are explicitly stated

**Severity:** N/A (well done)

### 2.3 Dense Language Detection

**Issue Found:**
- First paragraph contains: "seasonal naive, SARIMA and Prophet comparisons on a 12-month 2023 holdout"
- This is reasonable technical density for a data science portfolio

**Severity:** None (acceptable for target audience)

### 2.4 Caveats Before Main Result

**Assessment:** The README places the main results table prominently after the methodology section, not buried behind excessive caveats.

**Severity:** None

### 2.5 Missing Visual Orientation

**Issue Found:**
- No visual anchor (badge, status indicator, or diagram) at the top
- The results table is good but appears after several sections

**Recommendation:** Consider a "Quick Stats" or "At a Glance" section near the top with:
- 600,685 hourly observations → 168 monthly observations
- 5 monitoring sites across London
- 12-month holdout (2023)
- Best model: Seasonal SARIMA (RMSE 3.95)

**Severity:** Minor

---

## 3. Technical Interview Review

### 3.1 Why Monthly Target?

**Repository Explanation:**
- The project explicitly states it "narrows the scope to a single univariate time-series problem"
- The methodology explains the aggregation from hourly to monthly
- The limitations section acknowledges the univariate nature

**Assessment:** The choice is explained but could be more prominent as a deliberate modeling decision.

**Severity:** Minor (documentation clarity)

### 3.2 Why Time-Based Holdout?

**Repository Explanation:**
- README states: "The holdout is time-based and untouched during model fitting"
- Training period: 2010-01 to 2022-12 (156 months)
- Test period: 2023-01 to 2023-12 (12 months)

**Assessment:** Well-explained and appropriate for time-series forecasting.

**Severity:** None

### 3.3 Why Naive Baselines?

**Repository Explanation:**
- Both last-value naive and seasonal naive are implemented
- The seasonal naive baseline is especially relevant for yearly air quality patterns
- Results show seasonal naive (RMSE 6.509) significantly outperforms last-value naive (RMSE 10.482)

**Assessment:** The importance of the seasonal naive baseline is demonstrated by the results themselves.

**Severity:** None

### 3.4 Why Seasonal SARIMA Outperforms Non-Seasonal

**Repository Explanation:**
- Seasonal SARIMA (RMSE 3.950) vs ARIMA-style (RMSE 10.420)
- The seasonal structure is `(1, 1, 1, 12)` capturing yearly patterns
- NO₂ levels have strong seasonal patterns in urban environments

**Assessment:** The results clearly show the value of seasonal modeling. Domain context could be more explicit.

**Severity:** Minor (could add brief explanation of why air quality is seasonal)

### 3.5 SARIMAX vs SARIMA Terminology

**Repository Explanation:**
- README states: "Seasonal SARIMA model implemented with `statsmodels` `SARIMAX`"
- Explicitly states: "No exogenous regressors are used"
- Notebook says: "implemented with `statsmodels` `SARIMAX`" rather than claiming "SARIMAX modelling"

**Assessment:** Terminology is honest and precise. The project correctly says "SARIMA-style" and "implemented with SARIMAX" rather than claiming exogenous features.

**Severity:** None (well done)

### 3.6 Target Aggregation Method

**Repository Explanation:**
- README states: "Monthly mean NO2 across all available hourly readings from five selected London monitoring sites"
- Code shows: `.resample("MS").mean()`
- README clarifies: "This is not an equal-weight average of station-level monthly means"

**Assessment:** The aggregation method is clearly explained and the limitation is acknowledged.

**Severity:** None

### 3.7 Five-Site Representativeness

**Repository Explanation:**
- README states: "the aggregate series does not represent every London location"
- Data documentation lists the exact five sites
- Limitations section acknowledges the narrow scope

**Assessment:** Well-communicated limitation.

**Severity:** None

### 3.8 12-Month Holdout Limitations

**Repository Explanation:**
- README states: "the holdout contains only 12 monthly observations"
- Execution summary confirms the exact test range

**Assessment:** Limitation is explicitly stated.

**Severity:** None

### 3.9 Predictive vs Causal

**Repository Explanation:**
- README states: "Results should be interpreted as a portfolio evaluation... They should not be read as evidence of production readiness, causal inference, or complete London-wide air-quality coverage"

**Assessment:** Clear and appropriate disclaimer.

**Severity:** None

### 3.10 Prophet Comparison Fairness

**Repository Explanation:**
- Same monthly target used
- Same train/test split used
- Both notebooks use identical data loading and preprocessing
- Prophet comparison notebook explicitly states: "on the same monthly aggregate NO2 target and the same January to December 2023 holdout"

**Assessment:** The comparison is fair and this is well-documented.

**Severity:** None

### 3.11 Metric Consistency

**Verification:**
- CSV metrics match notebook outputs
- Both notebooks reproduce canonical saved values
- Execution validation report confirms reproducibility

**Assessment:** Metrics are consistent across notebooks, CSV, and documentation.

**Severity:** None

### 3.12 Source Modules vs Notebooks

**Verification:**
- Notebooks import from `src/data_processing.py`, `src/evaluation.py`, `src/plotting.py`
- Key functions are shared across notebooks
- No contradictory implementations found

**Assessment:** Good code organization with reusable modules.

**Severity:** None

### 3.13 Interview Defense Assessment

**Would the owner struggle to defend this in an interview?**

**Potential weak points to address:**
1. Why 5 sites specifically? → "top5_sites" naming suggests selection by completeness, but exact selection rule is not documented
2. Why monthly not daily? → Scope decision for univariate problem, but could be more explicit
3. What about weather data as exogenous features? → Explicitly excluded as univariate, but could acknowledge this as an extension

**Overall:** The project owner should be able to defend this work well with minor preparation on these points.

**Severity:** Minor (interview prep needed on selection rationale)

---

## 4. GitHub Maintainer Review

### 4.1 Repository Structure

**Assessment:** Clean and logical

```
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

**Severity:** None

### 4.2 README Navigation

**Assessment:** Good table of contents could be added, but the current structure is logical.

**Recommendation:** Consider adding anchor links for major sections.

**Severity:** Optional

### 4.3 Notebook Execution State

**Verification:**
- Both notebooks have executed outputs
- Cell execution order is sequential
- No execution gaps or incomplete cells
- Metrics match saved canonical values

**Severity:** None

### 4.4 Notebook Readability

**Assessment:** Good

**What works:**
- Clear section headers with markdown
- Code cells are reasonably sized
- Outputs are preserved
- Key results are highlighted

**Minor issue:**
- Some model summary outputs could be trimmed in future versions

**Severity:** Minor

### 4.5 Generated Outputs

**Assessment:** Complete and appropriate

- 5 PNG figures generated
- model_metrics.csv included
- execution_summary.json included
- All outputs are aggregate, no source data exposed

**Severity:** None

### 4.6 Relative Links

**Verification:**
- All README links use relative paths
- Links to outputs, notebooks, and reports work correctly
- No absolute file references found

**Severity:** None

### 4.7 Requirements

**Assessment:** Complete and specific

- All direct imports are represented
- Versions are pinned to validated environment
- Python compatibility implicit (3.11.11 used)

**Minor issue:**
- Python version requirement is not explicitly stated in requirements.txt

**Recommendation:** Add Python version requirement

**Severity:** Minor

### 4.8 Import Paths

**Verification:**
- Notebooks use dynamic PROJECT_ROOT resolution
- sys.path manipulation is clean and appropriate
- No hardcoded absolute paths remain

**Severity:** None

### 4.9 .gitignore

**Assessment:** Comprehensive

- Python artifacts covered
- Jupyter artifacts covered
- Data files excluded
- Outputs excluded (with README exceptions)

**Severity:** None

### 4.10 Documentation Consistency

**Cross-check:**
- README metrics ↔ model_metrics.csv: ✅ Consistent
- README metrics ↔ notebooks: ✅ Consistent
- Dataset description ↔ data/README.md: ✅ Consistent
- Site names across files: ✅ Consistent

**Severity:** None

### 4.11 Empty/Unnecessary Directories

**Assessment:** No empty or unnecessary directories found. All directories have purpose.

**Severity:** None

### 4.12 Stale Statements

**Issue Found:**
- README says "CSV file not included here because the exact acquisition and transformation path for this local artifact has not been fully reconstructed"

**Assessment:** This is accurate and appropriately cautious.

**Severity:** None (honest documentation)

### 4.13 Duplicated Information

**Assessment:** Some intentional duplication exists (metrics in README, CSV, and notebooks). This is appropriate for a portfolio project.

**Severity:** None

### 4.14 Conflicting Metrics

**Verification:** No conflicts found. All metrics are consistent.

**Severity:** None

### 4.15 Data-Acquisition Instructions

**Assessment:**
- `LONDON_NO2_DATA_PATH` environment variable method is documented
- data/README.md explains expected format
- No public download script yet (acknowledged limitation)

**Severity:** Important (for full public readiness)

### 4.16 Repository Size

**Assessment:** Appropriate for a portfolio project. No bloated artifacts included.

**Severity:** None

---

## 5. README Review

### 5.1 Top Section Strength

**Current Opening:**

```markdown
# London NO2 Forecasting

Forecasting a monthly aggregate London NO2 series from 2010 to 2023 using five monitoring sites, with seasonal naive, SARIMA and Prophet comparisons on a 12-month 2023 holdout.
```

**Assessment:** Strong opening that communicates the project clearly.

**Issue:** NO₂ appears without definition.

**Recommendation:** Consider a brief parenthetical: "NO₂ (nitrogen dioxide, an air pollutant)"

**Severity:** Minor

### 5.2 Main Result Visibility

**Assessment:** The results table appears after the methodology section. Consider moving it up or adding a "Quick Results" bullet list near the top.

**Current placement:** After ~60 lines of content

**Recommendation:** Add a "Key Results" section right after the opening paragraph.

**Severity:** Minor

### 5.3 Term Definitions

**Terms used in README:**

| Term | Defined/Understandable? | Notes |
|------|-------------------------|-------|
| NO₂ | Partial | Chemical formula - non-technical may not know |
| holdout | Partial | Could be briefly explained |
| seasonal naive | No | Technical forecasting term |
| ARIMA | No | Technical time-series term |
| SARIMA | No | Technical time-series term |
| SARIMAX | Partial | Explained as implementation class |
| Prophet | Partial | Named as Facebook/Meta library |
| RMSE | No | Technical metric |
| univariate | Partial | Used but not explained |

**Recommendation:** Consider a "Key Terms" section or brief inline explanations.

**Severity:** Minor

### 5.4 Technical Honesty vs Audit Report Style

**Assessment:** The README strikes a good balance. It's technically honest without reading like an internal audit report.

**What works:**
- Clear statements of scope
- Explicit limitations
- Honest data provenance status
- No unsupported claims

**Severity:** None

---

## 6. Visual Review

### 6.1 Overall Assessment

**All 5 PNG files reviewed:** Readable, well-labeled, and appropriate for GitHub display.

### 6.2 monthly_no2_series.png

**Assessment:** Excellent
- Clear title: "Monthly Mean NO2 Series"
- Labeled axes: Date, NO2 (ug/m3)
- Good date formatting
- Appropriate figure size
- Font sizes readable on GitHub

**Severity:** None

### 6.3 train_test_split.png

**Assessment:** Excellent
- Clear title: "Train/Test Split"
- Labeled axes with units
- Legend present (Train, Test)
- Clear visual distinction

**Severity:** None

### 6.4 sarima_forecast.png

**Assessment:** Excellent
- Clear title: "Seasonal SARIMA Forecast vs Actual"
- Labeled axes with units
- Legend present (Actual, Forecast)
- Story is understandable

**Severity:** None

### 6.5 prophet_forecast.png

**Assessment:** Excellent
- Clear title: "Tuned Prophet Forecast vs Actual"
- Labeled axes with units
- Legend present
- Consistent with SARIMA plot style

**Severity:** None

### 6.6 model_comparison.png

**Assessment:** Good
- Clear title: "Model Comparison by RMSE"
- Bar chart is appropriate
- Model names are visible (with rotation)
- Values are shown on bars

**Minor Issue:** Long model names could be abbreviated for better readability.

**Severity:** Minor

### 6.7 NO₂ Units

**Verification:** All plots consistently use "NO2 (ug/m3)" as the y-axis label.

**Severity:** None

### 6.8 Confidence Intervals

**Note:** Prophet confidence intervals are not shown in the forecast plot. This is acceptable as the comparison focuses on point forecasts.

**Severity:** None

---

## 7. Notebook Review

### 7.1 Notebook 01: SARIMA Forecasting

**Introduction:** Clear statement of role in the project.

**Cell Order:** Logical and sequential.

**Code Repetition:** Appropriate for educational clarity.

**Key Functions:** All come from src modules.

**Markdown Quality:** Explains decisions rather than merely describing code.

**Outputs:** Proportionate and relevant.

**Model Summaries:** Reasonably presented.

**Warnings:** Handled appropriately - no model warnings present.

**Conclusion:** Matches reproduced metrics.

**Limitations Section:** Specific and honest.

**Overall Assessment:** Well-structured notebook.

**Severity:** None

### 7.2 Notebook 02: Prophet Comparison

**Introduction:** Clear statement of role.

**Shared Workflow:** Explicitly uses same data processing.

**Outputs:** Proportionate.

**Model Comparison:** Fair comparison across models.

**Conclusion:** Honest assessment of relative performance.

**Limitations:** Consistent with SARIMA notebook.

**Overall Assessment:** Well-structured companion notebook.

**Severity:** None

### 7.3 Notebook Exposed Implementation Details

**Check:** Do notebooks suggest anything that contradicts the README?

**Findings:**
- No production readiness claimed
- No causal inference suggested
- No full-London coverage claimed
- No exogenous variables used
- No robust generalization claimed

**Severity:** None

---

## 8. Source-Code Review

### 8.1 Correctness

**Assessment:** Code appears correct for stated purposes.

**Severity:** None

### 8.2 Readability

**Assessment:** Clear variable names, good structure.

**Severity:** None

### 8.3 Type Hints

**Assessment:** Good use of type hints throughout (`Path`, `str`, `pd.DataFrame`, etc.)

**Severity:** None

### 8.4 Docstrings

**Assessment:** Clear and complete docstrings for all functions.

**Severity:** None

### 8.5 Error Handling

**Assessment:** Appropriate error handling with informative messages.

**Examples:**
- FileNotFoundError for missing CSV
- ValueError for empty datasets
- ValueError for missing columns
- ValueError for invalid train/test splits

**Severity:** None

### 8.6 Hidden Assumptions

**Potential Issues:**
- Seasonal period hardcoded as 12 in notebooks (acceptable for monthly data)
- Station names validated against exact tuple (appropriate for reproducibility)

**Severity:** None (acceptable assumptions)

### 8.7 Index Alignment

**Verification:** `check_index_alignment()` function ensures alignment before metrics computation.

**Severity:** None

### 8.8 Zero Handling in MAPE

**Verification:** Code returns NaN if actual values contain zeros.

```python
if (pd.Series(actual) == 0).any():
    return float("nan")
```

**Severity:** None

### 8.9 Train/Test Split Logic

**Verification:** Clear implementation of final-year holdout.

```python
train = monthly_series.iloc[:-test_periods].copy()
test = monthly_series.iloc[-test_periods:].copy()
```

**Severity:** None

### 8.10 Hard-Coded Model Assumptions

**Assessment:** Model parameters are in notebook code, not hidden in config. This is appropriate for a portfolio project.

**Severity:** None

### 8.11 Reusable vs Notebook-Specific Code

**Assessment:** Good separation. Core functionality in src/, modeling in notebooks.

**Severity:** None

---

## 9. Requirements and Environment Review

### 9.1 Direct Imports Representation

**Verification:**
- pandas ✅
- numpy ✅
- matplotlib ✅
- statsmodels ✅
- scikit-learn ✅
- prophet ✅
- jupyterlab ✅
- nbconvert ✅
- nbclient ✅

**Severity:** None

### 9.2 Unused Dependencies

**Assessment:** No obvious unused major dependencies.

**Severity:** None

### 9.3 Version Matching

**Verification:** Requirements match the validated execution environment from 2026-07-15.

**Severity:** None

### 9.4 Environment Recreatability

**Assessment:** Reasonably recreatable with pinned versions.

**Minor Issue:** Python version not specified in requirements.txt

**Recommendation:** Add `python>=3.11,<3.12` or similar

**Severity:** Minor

### 9.5 Python Compatibility

**Assessment:** Code uses modern Python features (type hints, f-strings). Python 3.11+ is implicit.

**Recommendation:** Make explicit in requirements or README.

**Severity:** Minor

### 9.6 Prophet Installation

**Assessment:** Prophet is listed as `prophet==1.3.0`. No misleading installation instructions.

**Severity:** None

---

## 10. Data Documentation Review

### 10.1 Required Information

**Assessment:** data/README.md provides:
- Expected filename ✅
- Required columns ✅
- Expected monitoring sites ✅
- Most likely provenance ✅
- Current status ✅

**Severity:** None

### 10.2 Station Codes

**Assessment:** All five station codes documented.

**Severity:** None

### 10.3 How to Obtain/Rebuild

**Assessment:** 
- Current status: exact acquisition path not fully reconstructed
- Recommended approach documented
- No public download script yet

**Severity:** Important (for full public readiness)

### 10.4 Why CSV Not Included

**Assessment:** Clearly explained: "exact acquisition and transformation path for this local artifact has not been fully reconstructed"

**Severity:** None

### 10.5 Provenance Points

**Assessment:** Comprehensive provenance investigation documented in separate report.

**Severity:** None

### 10.6 Licence Information

**Assessment:** 
- Source data likely under Open Government Licence
- Attribution requirements noted
- Redistribution status appropriately cautious

**Severity:** None

---

## 11. Licensing Review

### 11.1 Separation of Components

**LICENSE_NOTICE.md clearly separates:**
- Project code (not yet licensed)
- Source data (likely OGL)
- Derived data (uncertain for this exact artifact)
- External teaching material (acknowledged)
- Generated outputs (aggregate metrics only)

**Assessment:** Well-structured and appropriately cautious.

**Severity:** None

### 11.2 Code Licence Recommendation

**Assessment:** The project is ready for a standard open-source licence for the code.

**Recommendation:** MIT License

**Rationale:**
- Simple and widely understood
- Appropriate for educational/portfolio code
- No patent clauses or complex restrictions needed
- Compatible with common data science workflows

**Alternative:** BSD-3-Clause would also be appropriate.

**Severity:** Important (should be added before public release)

---

## 12. CV Claim Review

### 12.1 Claim 1

**Claim:** "Cleaned and aggregated more than 600,000 hourly air-quality observations from five London monitoring sites into a monthly NO2 time series."

**Assessment:** **Fully Supported**

**Evidence:**
- `600,685` raw rows confirmed in execution summary
- Five monitoring sites documented
- Monthly aggregation of 168 observations confirmed
- Preprocessing steps documented

**Caveat:** "Cleaned" may be overstated if minimal preprocessing was done. The code shows:
- Parsing timestamps
- Dropping invalid timestamps
- Dropping missing no2_level values
- Sorting chronologically

This is reasonable data preparation. "Cleaned" is acceptable but "prepared" might be more precise.

**Verdict:** Supported with minor qualification

### 12.2 Claim 2

**Claim:** "Compared naive baselines, ARIMA/SARIMAX and Prophet models using a time-based holdout covering the final 12 months."

**Assessment:** **Fully Supported**

**Evidence:**
- Last-value naive baseline implemented
- Seasonal naive baseline implemented
- ARIMA-style SARIMAX implemented
- Seasonal SARIMA implemented
- Default Prophet implemented
- Tuned Prophet implemented
- Time-based holdout: 2023-01 to 2023-12 (12 months)

**Verdict:** Fully supported

### 12.3 Claim 3

**Claim:** "Evaluated a seasonal SARIMAX model that achieved an RMSE of 3.95 on the 2023 holdout, compared with 6.51 for the seasonal naive baseline."

**Assessment:** **Fully Supported**

**Evidence:**
- Seasonal SARIMA RMSE: 3.950 (confirmed in CSV, notebooks, README)
- Seasonal naive RMSE: 6.509 (confirmed in CSV, notebooks, README)
- 2023 holdout confirmed

**Terminology Note:** "SARIMAX" in the claim could imply exogenous variables to a technical reader. However, the repository explicitly states no exogenous regressors are used.

**Verdict:** Fully supported, with note on terminology

---

## 13. GitHub Metadata Recommendations

### 13.1 Repository Name

**Current:** `london-no2-forecasting`

**Assessment:** Clear, concise, appropriate. No change needed.

### 13.2 Short Description (≤100 characters)

**Recommendation:**
```
Monthly London NO₂ forecasting with SARIMA and Prophet (2010-2023)
```

**Character count:** 67 characters

**Alternative:**
```
Time-series forecasting of London air quality: SARIMA vs Prophet comparison
```

**Character count:** 72 characters

### 13.3 GitHub Topics (6-10 recommended)

**Recommended Topics:**
```
time-series
forecasting
sarima
prophet
air-quality
london-air-quality
statsmodels
python
jupyter
data-science
```

**Rationale:**
- Specific to the project domain and methods
- Not overly broad (no "machine-learning" generic tag)
- Includes implementation details (python, jupyter, statsmodels)

---

## 14. Blocking Issues

**Count: 0**

No blocking issues found. The repository is well-structured, honest about limitations, and technically sound.

---

## 15. Important Issues

**Count: 4**

1. **Python version not specified in requirements.txt**
   - Should add `python>=3.11` or similar
   - Environment explicitly used 3.11.11

2. **No code licence selected**
   - LICENSE_NOTICE.md says licensing not finalized
   - Recommendation: MIT License for code

3. **No public data acquisition script**
   - README and data/README.md explain the situation honestly
   - For full public readiness, consider documenting a rebuild path

4. **Monthly vs daily rationale could be more prominent**
   - Scope is clear but design decision could be better explained
   - This affects interview defense preparation

---

## 16. Minor Issues

**Count: 8**

1. NO₂ appears without definition in opening paragraph
2. Results table appears after methodology section (consider earlier placement)
3. Technical terms (RMSE, SARIMA, holdout) used before explicit definition
4. Model comparison chart uses long model names (could be abbreviated)
5. No "At a Glance" or "Quick Stats" section near top of README
6. No table of contents anchor links in README
7. Some model summary outputs in notebooks could be trimmed
8. Seasonal rationale for air quality could be more explicit

---

## 17. Optional Improvements

**Count: 7**

1. Add a "Key Terms" section to README
2. Add GitHub badges (Python version, license status)
3. Add an "At a Glance" stats section
4. Add anchor links for README navigation
5. Abbreviate model names in comparison chart
6. Add brief explanation of why air quality is seasonal
7. Add table of contents to README

---

## 18. Interview Preparation Points

**Key questions to prepare for:**

1. **Why 5 specific sites?** → Current: "top5_sites" naming; Need: Selection rationale (completeness? coverage?)

2. **Why monthly not daily?** → Current: Univariate scope decision; Need: Explicit rationale (computational simplicity, seasonal pattern focus, reducing noise)

3. **Why not include weather data?** → Current: Univariate scope; Need: Acknowledge as valuable extension

4. **What about the small test set?** → Current: 12 months acknowledged; Need: Emphasize this is a portfolio demonstration, not production validation

5. **Why SARIMAX if no exogenous variables?** → Current: Honest explanation; Need: Ready answer: It's the statsmodels implementation class

---

## 19. Final Publication Checklist

| Item | Status | Severity |
|------|--------|----------|
| README explains project clearly | ✅ | - |
| Results table present and correct | ✅ | - |
| Models compared fairly | ✅ | - |
| Metrics consistent across files | ✅ | - |
| Notebook execution state | ✅ | - |
| Source modules reusable | ✅ | - |
| Requirements complete | ⚠️ | Minor - add Python version |
| .gitignore appropriate | ✅ | - |
| Data acquisition explained | ⚠️ | Important - could add script |
| Code licence selected | ⚠️ | Important - add MIT |
| No absolute paths | ✅ | - |
| No user information | ✅ | - |
| No row-level source data exposed | ✅ | - |
| Visual outputs appropriate | ✅ | - |
| Limitations stated | ✅ | - |
| No production readiness claim | ✅ | - |
| CV claims supported | ✅ | - |

---

## 20. Final Recommendation

**Verdict:** `ready after minor corrections`

**Summary:** This is a strong portfolio project. The repository has been thoughtfully audited, cleaned, and documented. The main areas for improvement are:

1. **Important:** Add MIT License for the code
2. **Important:** Specify Python version in requirements
3. **Minor:** Improve README structure with earlier results visibility
4. **Minor:** Add brief definitions for technical terms

**Path to Publication:**
1. Add LICENSE file with MIT License
2. Add `python>=3.11` to requirements.txt
3. Optional: Improve README structure for non-technical readers
4. Optional: Add data acquisition documentation

**Pinned Repository Suitability:** **YES**

This project is suitable to be one of the three pinned portfolio repositories after the important corrections are applied. It demonstrates:
- Clear problem formulation
- Appropriate methodology
- Honest limitation acknowledgment
- Good code organization
- Professional documentation

---

## Review Statistics

| Category | Count |
|----------|-------|
| Blockers | 0 |
| Important | 4 |
| Minor | 8 |
| Optional | 7 |

---

## Report Metadata

- **Review Date:** 2026-07-15
- **Review Method:** Static file analysis
- **Files Reviewed:** 20+
- **Lines of Code Reviewed:** ~1,500+
- **Notebook Cells Reviewed:** 70+
- **Visual Outputs Reviewed:** 5

---

**Report Path:** `reports/final-publication-review.md`

---

## CV Wording Guidance (Note for Repository Owner)

**Current claim:** "Cleaned and aggregated more than 600,000 hourly air-quality observations..."

**Preferred precise alternative:** "Prepared and aggregated more than 600,000 hourly air-quality observations..."

**Rationale:** Both wordings are supportable, but "prepared" describes the actual preprocessing (parsing timestamps, dropping invalid rows, aggregating to monthly) more precisely than "cleaned," which might imply more extensive data-quality remediation.

**Status:** This is a CV wording suggestion only. The repository README already uses more precise language ("prepared and aggregated" in some sections), so no README changes are needed solely to mirror CV language.
