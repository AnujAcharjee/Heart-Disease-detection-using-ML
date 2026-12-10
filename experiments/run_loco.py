"""Run the 4-cohort Leave-One-Centre-Out (LOCO) experiment and save all results."""

from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import pandas as pd

from src.data import COHORT_FILES, load_cohort_data
from src.evaluate import (
    compute_binary_metrics,
    paired_error_comparison,
    plot_calibration_by_centre,
    plot_roc_by_centre,
)
from src.pipeline import FoldResult, run_loco_fold

CENTRES = list(COHORT_FILES.keys())
MODELS = [
    ("logreg", "Regularized Logistic Regression"),
    ("voting", "Compact Soft-Voting Ensemble"),
]
TARGET_SENSITIVITY = 0.85
RANDOM_STATE = 42


def run_suite(
    drop_within_duplicates: bool,
    results_dir: Path,
    make_plots: bool,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Execute full 4-centre LOCO benchmark and return metrics, fold counts, and paired errors."""
    df = load_cohort_data(
        data_dir=ROOT_DIR / "datasets" / "raw",
        drop_within_duplicates=drop_within_duplicates,
    )

    metric_rows: list[dict] = []
    fold_rows: list[dict] = []
    paired_rows: list[dict] = []

    for model_key, model_label in MODELS:
        centre_probs: dict[str, dict[str, tuple]] = {}

        for centre in CENTRES:
            y_test = df.loc[df["centre"] == centre, "target"].to_numpy(dtype=int)

            res_base: FoldResult = run_loco_fold(
                df,
                held_out_centre=centre,
                model_name=model_key,
                use_smotenc=False,
                target_sensitivity=TARGET_SENSITIVITY,
                random_state=RANDOM_STATE,
            )
            res_smote: FoldResult = run_loco_fold(
                df,
                held_out_centre=centre,
                model_name=model_key,
                use_smotenc=True,
                target_sensitivity=TARGET_SENSITIVITY,
                random_state=RANDOM_STATE,
            )

            centre_probs[centre] = {
                "Unresampled": (y_test, res_base.test_probs),
                "SMOTENC (1:1)": (y_test, res_smote.test_probs),
            }

            for res in (res_base, res_smote):
                fold_rows.append({
                    "model": model_key,
                    "held_out_centre": centre,
                    "use_smotenc": res.use_smotenc,
                    "n_train_neg_before": res.n_train_neg_before,
                    "n_train_pos_before": res.n_train_pos_before,
                    "n_train_neg_after": res.n_train_neg_after,
                    "n_train_pos_after": res.n_train_pos_after,
                    "chosen_c": res.chosen_c,
                    "oof_sens_at_050": round(res.oof_sensitivity_at_050, 4),
                    "tuned_threshold": res.tuned_threshold,
                    "oof_sens_at_tuned": round(res.oof_sensitivity_at_tuned, 4),
                })

            conditions = [
                ("C1_Baseline_Fixed", False, 0.50, res_base.test_probs),
                ("C2_Baseline_Tuned", False, res_base.tuned_threshold, res_base.test_probs),
                ("C3_SMOTENC_Fixed", True, 0.50, res_smote.test_probs),
                ("C4_SMOTENC_Tuned", True, res_smote.tuned_threshold, res_smote.test_probs),
            ]
            for cond_name, smote_flag, tau, probs in conditions:
                m = compute_binary_metrics(y_test, probs, threshold=tau, seed=RANDOM_STATE)
                metric_rows.append({
                    "model": model_key,
                    "held_out_centre": centre,
                    "condition": cond_name,
                    "use_smotenc": smote_flag,
                    "threshold": tau,
                    **m,
                })

            paired = paired_error_comparison(
                y_test,
                res_base.test_probs,
                res_base.tuned_threshold,
                res_smote.test_probs,
                res_smote.tuned_threshold,
            )
            paired_rows.append({
                "model": model_key,
                "held_out_centre": centre,
                "baseline_tuned_threshold": res_base.tuned_threshold,
                "smotenc_tuned_threshold": res_smote.tuned_threshold,
                **paired,
            })

        if make_plots:
            plot_calibration_by_centre(
                centre_probs,
                model_label=model_label,
                out_path=results_dir / f"calibration_{model_key}.png",
            )
            plot_roc_by_centre(
                centre_probs,
                model_label=model_label,
                out_path=results_dir / f"roc_{model_key}.png",
            )

    return pd.DataFrame(metric_rows), pd.DataFrame(fold_rows), pd.DataFrame(paired_rows)


def main() -> None:
    results_dir = ROOT_DIR / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    print("Running primary LOCO benchmark (n=920)...")
    metrics_df, folds_df, paired_df = run_suite(
        drop_within_duplicates=False,
        results_dir=results_dir,
        make_plots=True,
    )
    metrics_df.to_csv(results_dir / "metrics_by_centre.csv", index=False)
    folds_df.to_csv(results_dir / "fold_counts.csv", index=False)
    paired_df.to_csv(results_dir / "paired_errors.csv", index=False)

    print("Running duplicate-exclusion sensitivity check (n=918)...")
    metrics_nodup, _, paired_nodup = run_suite(
        drop_within_duplicates=True,
        results_dir=results_dir,
        make_plots=False,
    )
    metrics_nodup.to_csv(results_dir / "metrics_no_duplicates.csv", index=False)
    paired_nodup.to_csv(results_dir / "paired_errors_no_duplicates.csv", index=False)

    print("\n=== Fold Counts & Thresholds ===")
    print(folds_df.to_string(index=False))
    print("\n=== Paired Error Comparison (C2 Baseline-Tuned vs C4 SMOTENC-Tuned) ===")
    print(paired_df.to_string(index=False))
    print("\nSaved all tables and plots to results/.")


if __name__ == "__main__":
    main()
