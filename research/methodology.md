# Proposed Research Methodology (Phase 8)

**Project:** Oversampling versus threshold adjustment for coronary artery disease detection across four UCI cohorts  
**Status:** Approved — 10 December 2026 (ready for Phase 9 implementation)  
**Execution Format:** Modular, CPU-only Python (`.py`) scripts in `src/` and `experiments/`, saving all outputs to `results/`.

---

## 1. Dataset and Outcome Definition

- **Source:** Four processed UCI Heart Disease files in [datasets/raw/](../datasets/raw/):
  - Cleveland (`303` rows), Hungarian (`294` rows), Switzerland (`123` rows), VA Long Beach (`200` rows) → `920` total records.
- **Outcome (`num`):** Binarized to `0` (absent, `num = 0`) vs. `1` (present, `num ∈ {1, 2, 3, 4}`). Natural prevalence is preserved in every held-out test centre.
- **Duplicate handling:** Retain all `920` records in the primary analysis (matching published 4-cohort benchmarks and the fold counts in [research-gap.md](research-gap.md) §6), and record a secondary sensitivity check excluding the `2` exact within-cohort duplicate rows (`1` in Hungarian, `1` in VA Long Beach).

---

## 2. Predictor Selection and Leakage-Free Preprocessing

Based on [data-audit.md](data-audit.md):
- **Excluded predictors:**
  - `ca` (`95.9%–99.0%` missing outside Cleveland) and `thal` (`42.3%–90.5%` missing outside Cleveland).
  - `chol` (`100.0%` zero-coded in Switzerland and `24.5%` zero-coded in VA Long Beach).
- **Primary predictor set (`10` common clinical variables):**
  - **Continuous (`4`):** `age`, `trestbps`, `thalach`, `oldpeak`
  - **Categorical / Binary (`6`):** `sex`, `cp`, `fbs`, `restecg`, `exang`, `slope`
- **Anomaly cleaning:** Recode explicit missing tokens (`?`, `-9`, `-9.0`) and physiologically invalid `trestbps <= 0` (`1` row in VA) as `NaN` prior to training-fold imputation. Retain `oldpeak < 0` values (`11` rows in Switzerland, `1` in VA; range `-2.6` to `-0.1`) as valid continuous ST-shift measurements rather than missing values.
- **No missingness-indicator flags:** Avoid adding missing-value indicator columns so the model cannot infer hospital identity from missingness patterns.
- **Strictly training-only pipeline order:**
  1. Fit missing-value imputation on the training fold only (`median` for continuous, `most_frequent` for categorical).
  2. *(SMOTENC arm only)* Apply `SMOTENC` (`sampling_strategy=1.0`, `random_state=42`) on the imputed training data using the `6` categorical column indices.
  3. One-hot encode nominal categoricals (`cp`, `restecg`, `slope`) and standardize continuous features (`StandardScaler`), fit on the training data only.
  4. Fit the classifier.

---

## 3. Validation Design: Leave-One-Centre-Out (LOCO)

- **Outer loop (`4` folds):** Hold out one complete hospital cohort as the untouched test set; combine the remaining three cohorts as the development set.
- **Inner loop (`5`-fold CV stratified by `(centre, outcome)` on development data):**
  - Collect **out-of-fold (OOF)** predicted probabilities across the development patients.
  - Inside each inner training fold, tune `LogisticRegression` regularization `C` via nested inner CV (`3`-fold stratified) so OOF probabilities used for threshold selection never reuse `C`-selection predictions.
  - For the SMOTENC arm, apply imputation and `SMOTENC` strictly inside each inner training fold (never on the inner validation fold). When training class counts are already equal (as in the VA Long Beach fold), pass training data through unchanged.

---

## 4. Models and Experimental Conditions (2×2 Design)

To keep the comparison controlled and CPU-feasible:
1. **Primary Model:** Regularized Logistic Regression (`LogisticRegression`, L2 penalty, `C` tuned over `[0.01, 0.1, 1.0, 10.0]`).
2. **Secondary Model:** Compact Soft-Voting Ensemble (`LogisticRegression` + `RandomForestClassifier` + `GradientBoostingClassifier` with fixed, lightweight CPU settings).

For **each model** and **each held-out centre**, evaluate **four conditions** on the exact same test patients:

| Condition | Training Resampling | Decision Threshold |
| :--- | :--- | :--- |
| **C1: Baseline-Fixed** | None (observed training class counts) | Fixed `0.50` |
| **C2: Baseline-Tuned** | None (observed training class counts) | Tuned on development OOF probabilities |
| **C3: SMOTENC-Fixed** | `1:1` SMOTENC on training data only | Fixed `0.50` |
| **C4: SMOTENC-Tuned** | `1:1` SMOTENC on training data only | Tuned on development OOF probabilities |

- **Sensitivity-matched threshold rule:** Select the **highest** threshold $\tau \in [0.01, 0.99]$ (step `0.01`) achieving **pooled OOF development sensitivity** $\ge 0.85$ across all development patients (or maximum achievable sensitivity if `< 0.85`). Freeze $\tau$ before evaluating on the held-out centre.
- **Reproducibility:** Fixed `random_state = 42` for all splits, SMOTENC, and classifiers; record realized training class counts per fold.

---

## 5. Evaluation Metrics and Reporting

Report **per-centre results** before any pooled summary, using identical test denominators:
1. **Classification & Error Counts:** `N`, `TP`, `FP`, `FN`, `TN`, Sensitivity, Specificity (with 95% Wilson confidence intervals), and paired error differences (`FN` and `FP`) between **C2** and **C4** on the same patients.
2. **Discrimination:** ROC AUC (with 95% bootstrap confidence intervals).
3. **Probability Calibration:** Brier score, mean predicted probability vs. observed site prevalence, and calibration plots (treating Switzerland's calibration plot as descriptive due to its `8` negative cases).

---

## 6. Planned Code & Output Structure

- `src/data.py`: Load raw UCI files, binarize `num`, clean invalid values, return cohort-labeled DataFrame.
- `src/pipeline.py`: Leakage-free preprocessing, `SMOTENC` wrapper, model builders, and OOF threshold selector.
- `src/evaluate.py`: Confusion counts, Wilson CIs, bootstrap AUROC CIs, Brier score, and matplotlib calibration/ROC plots.
- `experiments/run_loco.py`: Main CLI script running all 4 LOCO folds, both models, all 4 conditions, plus the duplicate-exclusion sensitivity check.
- `results/`: Saved CSV tables (`metrics_by_centre.csv`, `fold_counts.csv`, `paired_errors.csv`) and PNG figures.

**Dependencies:** `numpy`, `pandas`, `scikit-learn`, `imbalanced-learn`, `matplotlib` (all standard open-source CPU packages).
