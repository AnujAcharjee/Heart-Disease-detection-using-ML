# UCI Heart Disease Four-Cohort Data Audit

**Date:** 10 December 2026  
**Source files:** [datasets/raw/](../datasets/raw/) (`processed.cleveland.data`, `processed.hungarian.data`, `processed.switzerland.data`, `processed.va.data`)  
**Total records:** 920 across 4 cohorts (13 predictors + 1 outcome `num`).

## 1. Cohort Sizes and Class Distribution (`num`: `0` vs. `1–4`)

| Cohort | Total Rows | Negative (`0`) | Positive (`1–4`) | Complete Rows (All 14 Cols) | Within-Cohort Exact Duplicates |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cleveland | 303 | 164 (54.1%) | 139 (45.9%) | 297 (98.0%) | 0 |
| Hungarian | 294 | 188 (63.9%) | 106 (36.1%) | 1 (0.3%) | 1 |
| Switzerland | 123 | 8 (6.5%) | 115 (93.5%) | 0 (0.0%) | 0 |
| VA Long Beach | 200 | 51 (25.5%) | 149 (74.5%) | 1 (0.5%) | 1 |
| **Total** | **920** | **411 (44.7%)** | **509 (55.3%)** | **299 (32.5%)** | **2** |

- **Cross-cohort duplicates:** 0 exact full-row duplicates and 0 exact feature-only duplicates across the 4 files.

## 2. Explicit Missing Values (`?` / `-9`) by Cohort

| Feature | Cleveland (`303`) | Hungarian (`294`) | Switzerland (`123`) | VA Long Beach (`200`) |
| --- | ---: | ---: | ---: | ---: |
| `age`, `sex`, `cp` | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| `trestbps` | 0 (0.0%) | 1 (0.3%) | 2 (1.6%) | 56 (28.0%) |
| `chol` | 0 (0.0%) | 23 (7.8%) | 0 (0.0%)* | 7 (3.5%)* |
| `fbs` | 0 (0.0%) | 8 (2.7%) | 75 (61.0%) | 7 (3.5%) |
| `restecg` | 0 (0.0%) | 1 (0.3%) | 1 (0.8%) | 0 (0.0%) |
| `thalach` | 0 (0.0%) | 1 (0.3%) | 1 (0.8%) | 53 (26.5%) |
| `exang` | 0 (0.0%) | 1 (0.3%) | 1 (0.8%) | 53 (26.5%) |
| `oldpeak` | 0 (0.0%) | 0 (0.0%) | 6 (4.9%)* | 56 (28.0%)* |
| `slope` | 0 (0.0%) | 190 (64.6%) | 17 (13.8%) | 102 (51.0%) |
| `ca` | 4 (1.3%) | 291 (99.0%) | 118 (95.9%) | 198 (99.0%) |
| `thal` | 2 (0.7%) | 266 (90.5%) | 52 (42.3%) | 166 (83.0%) |

\* **Zero / negative anomalies (likely uncoded missingness or measurement artifacts):**
- **Switzerland:** `chol <= 0` in **123 / 123 (100.0%)** records (all cholesterol values are `0`); `oldpeak < 0` in **11** records.
- **VA Long Beach:** `chol <= 0` in **49 / 200 (24.5%)** records; `trestbps <= 0` in **1** record; `oldpeak < 0` in **1** record.

## 3. Implications for the Proposed Research Gap

1. **Specialist features (`ca`, `thal`, and largely `slope`) cannot be used as complete common predictors** across all 4 centres (`ca` is 95.9%–99.0% missing and `thal` is 42.3%–90.5% missing outside Cleveland; `slope` is 51.0%–64.6% missing in VA and Hungary).
2. **`chol = 0` must be treated as missing** (not zero cholesterol), especially in Switzerland (100% zero) and VA (24.5% zero), or `chol` must be excluded/imputed carefully within training folds—noting that a feature 100% missing in Switzerland cannot be imputed from Switzerland itself.
3. **Class prevalence shifts sharply across sites** (36.1% positive in Hungary vs. 93.5% positive in Switzerland), while the pooled dataset is nearly balanced (44.7% negative vs. 55.3% positive). Furthermore, Switzerland has only **8 negative cases**, making per-site specificity and threshold/calibration estimates very noisy there.
4. **Conclusion for Step 1A:** The 4 cohorts are clean of cross-site duplicates and usable for cross-centre evaluation **only if** the predictor set is restricted to common/imputable clinical variables (dropping `ca` and `thal`, and deciding how to handle `slope`, `fbs`, and zero-coded `chol`) and if Switzerland's 8-negative-case limitation is explicitly accounted for.
