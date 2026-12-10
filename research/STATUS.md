# Research status

## Literature review · 10 December 2026

Reviewed the five supplied papers and checked the reported results against their methods and tables. The [literature review](../literature-reviews/heart-disease-machine-learning.md) is also available in [Notion](https://app.notion.com/p/43281c4021958174890df366bb0ed27e).

The suggested next step is to check source-centre identifiers, duplicate records and feature availability before selecting a research gap. The proposed cross-centre evaluation awaits approval.

## Research scope · 10 December 2026

The [research gap analysis](research-gap.md) evaluates three candidate scopes: oversampling versus threshold adjustment, outlier exclusion, and specialist-test availability. The recommended scope is the first. Published work already covers four-centre ensemble validation and the general calibration effects of rebalancing.

## UCI cohort data audit · 10 December 2026

Downloaded the four processed UCI Heart Disease files into `datasets/raw/` and completed the [data audit](data-audit.md) (920 total rows, 0 cross-cohort duplicates, 2 within-cohort duplicates). Key findings: `ca` (95.9%–99.0% missing) and `thal` (42.3%–90.5% missing) are mostly absent outside Cleveland; `chol <= 0` occurs in 100% of Switzerland (123/123) and 24.5% of VA Long Beach (49/200); and class prevalence shifts from 36.1% positive (Hungary) to 93.5% positive (Switzerland, only 8 negatives).

Status: **Pending Approval**. The next decision is whether to adopt the recommended scope (with a common-feature set excluding `ca`/`thal` and explicit handling of `chol=0` and Switzerland's small negative count), or adjust the research gap before moving to objectives and methodology.

## Focused novelty check · 10 December 2026

Four-cohort held-out calibration and site-level error counts have published precedents. The [updated gap analysis](research-gap.md) identifies a narrower contribution in the comparison at matched development sensitivity. A recount of the four processed UCI files found that balancing the three development cohorts to parity would add 123 negatives, 180 negatives, 9 positives or no records, depending on the held-out cohort.

## Research gap decision & implementation format · 10 December 2026

- **Research gap status:** **Approved** by user on 10 December 2026 (Option 1: oversampling versus threshold adjustment across the four UCI cohorts at matched development sensitivity).
- **Implementation format:** Plain Python scripts (`.py`) in `src/` and `experiments/` (CPU-only, no Jupyter notebooks required for execution).
- **Problem, objectives, questions, and scope:** Drafted in [problem-and-objectives.md](problem-and-objectives.md).
- **Proposed methodology:** Finalized and **Approved** in [methodology.md](methodology.md) on 10 December 2026 (10 common predictors excluding `ca`/`thal`/`chol`, 4-fold LOCO validation with `(centre, outcome)`-stratified inner 5-fold CV and nested `C` tuning, Logistic Regression + compact Voting Ensemble, 2×2 SMOTENC vs. `0.85`-sensitivity-tuned threshold comparison).
- **Implementation & Experimentation (Phases 9–10):** Completed on 10 December 2026 using modular Python scripts ([src/data.py](../src/data.py), [src/pipeline.py](../src/pipeline.py), [src/evaluate.py](../src/evaluate.py), [experiments/run_loco.py](../experiments/run_loco.py)). Outputs saved in `results/` (`metrics_by_centre.csv`, `fold_counts.csv`, `paired_errors.csv`, duplicate-exclusion sensitivity CSVs, and calibration/ROC plots).
- **Current phase:** Phase 11 — Research Manuscript Preparation (`manuscript/synopsis.md`, `7thSemProjectReport/main.pdf`, and `manuscript/synopsis.pdf` completed; full research manuscript pending).
