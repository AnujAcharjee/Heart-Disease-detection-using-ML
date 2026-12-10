# Research Problem, Objectives, Questions, and Scope

**Working Title:** Oversampling versus threshold adjustment for coronary artery disease detection across four UCI cohorts  
**Based on:** Approved research gap in [research-gap.md](research-gap.md) and cohort findings in [data-audit.md](data-audit.md).

---

## 1. Research Problem Definition (Phase 4)

Recent studies on heart disease classification report large accuracy gains when combining synthetic oversampling (such as SMOTE) with ensemble models on single-cohort splits, yet those gains can conflate balancing effects with feature selection or pre-split preprocessing, and do not test whether models generalize to unseen hospitals. Across the four UCI Heart Disease cohorts (`920` records total), class prevalence shifts sharply by site (from `36.1%` positive in Hungary to `93.5%` positive in Switzerland), meaning that 1:1 balancing in leave-one-centre-out training adds negative synthetic cases in two folds (`123` and `180`), only `9` positive cases in Switzerland, and `0` in VA Long Beach. It remains empirically unclear whether training-only categorical-aware oversampling (SMOTENC) alters missed cases, false positives, or probability calibration at an unseen centre compared with simply tuning the decision threshold of an unresampled model to the same development sensitivity.

---

## 2. Research Aim and Objectives (Phase 5)

**Aim:** To evaluate, in a leakage-free leave-one-centre-out benchmark across the four UCI Heart Disease cohorts, whether training-only 1:1 SMOTENC oversampling provides measurable diagnostic or probability-calibration benefits over development-tuned threshold adjustment at matched development sensitivity.

**Objectives:**
1. **Standardize and audit the multi-centre dataset:** Construct a reproducible preprocessing specification across the four raw UCI cohorts (`920` records) with explicit handling of missing specialist variables (`ca`, `thal`), zero-coded `chol`, and within-cohort duplicates.
2. **Build a leakage-free cross-centre pipeline:** Implement modular Python (`.py`) scripts in `src/` and `experiments/` where imputation, encoding, scaling, SMOTENC resampling, and threshold selection run strictly inside training data for each held-out cohort.
3. **Conduct a controlled 2×2 operating-point comparison:** Evaluate unresampled vs. 1:1 SMOTENC training crossed with a fixed `0.50` threshold vs. a development-tuned sensitivity-matched threshold on identical held-out patients using regularized logistic regression (and a compact voting ensemble if specified in methodology).
4. **Quantify site-level errors, calibration, and uncertainty:** Report per-centre confusion counts (`TP`, `FP`, `FN`, `TN`), achieved sensitivity, specificity, ROC AUC, Brier score, and calibration plots with uncertainty intervals, documenting small-sample limits (such as Switzerland's `8` negative cases).

---

## 3. Research Questions (Phase 6)

- **RQ1 (Detection vs. False Alarms):** When models trained with and without 1:1 SMOTENC target the same out-of-fold development sensitivity, how do their missed cases (false negatives) and false positives differ on each held-out UCI cohort?
- **RQ2 (Threshold Transferability):** How closely does the sensitivity targeted on three development centres transfer to the fourth unseen centre, and how does it compare with using a fixed `0.50` threshold?
- **RQ3 (Probability Calibration):** How does training-only 1:1 SMOTENC affect predicted probability accuracy (Brier score and calibration plots) across centres compared with the unresampled model?
- **RQ4 (Fold-Specific Balancing Effect):** How do outcomes differ across folds where 1:1 balancing synthesizes negatives (Cleveland, Hungary), synthesizes positives (Switzerland), or adds zero synthetic records (VA Long Beach)?

---

## 4. Scope, Assumptions, and Exclusions (Phase 7)

### Scope
- **Data:** The four processed UCI Heart Disease cohorts in [datasets/raw/](../datasets/raw/) (Cleveland `303`, Hungarian `294`, Switzerland `123`, VA Long Beach `200`), predicting binary angiographic status (`num = 0` vs. `1–4`).
- **Execution:** Reproducible, CPU-compatible Python (`.py`) scripts with fixed random seeds, saving all outputs to `results/`.

### Assumptions
- Differences across the four UCI sites reflect combined variations in referral patterns, prevalence, and measurement availability rather than pure geographic differences.
- Restricting the primary model inputs to common clinical predictors available across all four centres avoids leaking site identity via missingness patterns.

### Exclusions
- **No clinical deployment claims:** The system is strictly an academic ML research prototype, not a clinically validated diagnostic tool.
- **No new model architectures or deep learning:** Focuses on controlled comparison with regularized logistic regression (and optionally one compact voting ensemble).
- **No secondary scopes mixed in:** Training-time outlier removal and specialist-test ablation remain out of the primary experiment so the balancing-vs-threshold comparison stays clean.
