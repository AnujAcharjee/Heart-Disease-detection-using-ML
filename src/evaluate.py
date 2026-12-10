"""Evaluation metrics, Wilson/bootstrap intervals, paired error tests, and plots."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import binomtest
from sklearn.calibration import calibration_curve
from sklearn.metrics import brier_score_loss, roc_auc_score, roc_curve


def wilson_ci(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    """Compute 95% Wilson score confidence interval for a binomial proportion."""
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    denom = 1.0 + (z ** 2) / n
    center = (p + (z ** 2) / (2.0 * n)) / denom
    half = (z * np.sqrt((p * (1.0 - p) + (z ** 2) / (4.0 * n)) / n)) / denom
    return max(0.0, float(center - half)), min(1.0, float(center + half))


def bootstrap_auroc_ci(
    y_true: np.ndarray,
    y_prob: np.ndarray,
    n_boot: int = 1000,
    seed: int = 42,
) -> tuple[float, float]:
    """Compute percentile bootstrap 95% CI for ROC AUC on one test cohort."""
    rng = np.random.default_rng(seed)
    n = len(y_true)
    scores: list[float] = []
    for _ in range(n_boot):
        idx = rng.integers(0, n, size=n)
        if len(np.unique(y_true[idx])) < 2:
            continue
        scores.append(float(roc_auc_score(y_true[idx], y_prob[idx])))
    if not scores:
        return float("nan"), float("nan")
    return float(np.percentile(scores, 2.5)), float(np.percentile(scores, 97.5))


def compute_binary_metrics(
    y_true: np.ndarray,
    y_prob: np.ndarray,
    threshold: float,
    seed: int = 42,
) -> dict[str, float | int]:
    """Compute confusion counts, sensitivity/specificity with Wilson CIs, AUROC, and Brier."""
    y_pred = (y_prob >= threshold).astype(int)

    tp = int(np.sum((y_true == 1) & (y_pred == 1)))
    fn = int(np.sum((y_true == 1) & (y_pred == 0)))
    fp = int(np.sum((y_true == 0) & (y_pred == 1)))
    tn = int(np.sum((y_true == 0) & (y_pred == 0)))

    n_pos = tp + fn
    n_neg = tn + fp
    sensitivity = tp / n_pos if n_pos > 0 else float("nan")
    specificity = tn / n_neg if n_neg > 0 else float("nan")

    sens_lo, sens_hi = wilson_ci(tp, n_pos)
    spec_lo, spec_hi = wilson_ci(tn, n_neg)

    auroc = float(roc_auc_score(y_true, y_prob)) if len(np.unique(y_true)) == 2 else float("nan")
    auc_lo, auc_hi = bootstrap_auroc_ci(y_true, y_prob, seed=seed)

    brier = float(brier_score_loss(y_true, y_prob))
    return {
        "n": int(len(y_true)),
        "n_pos": n_pos,
        "n_neg": n_neg,
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "tn": tn,
        "sensitivity": sensitivity,
        "sens_ci_low": sens_lo,
        "sens_ci_high": sens_hi,
        "specificity": specificity,
        "spec_ci_low": spec_lo,
        "spec_ci_high": spec_hi,
        "roc_auc": auroc,
        "auc_ci_low": auc_lo,
        "auc_ci_high": auc_hi,
        "brier_score": brier,
        "mean_pred_prob": float(np.mean(y_prob)),
        "observed_prevalence": float(np.mean(y_true)),
    }


def paired_error_comparison(
    y_true: np.ndarray,
    prob_base: np.ndarray,
    thresh_base: float,
    prob_smote: np.ndarray,
    thresh_smote: float,
) -> dict[str, float | int]:
    """Compare Baseline-Tuned vs. SMOTENC-Tuned errors on the exact same test patients."""
    pred_base = (prob_base >= thresh_base).astype(int)
    pred_smote = (prob_smote >= thresh_smote).astype(int)

    fn_base = int(np.sum((y_true == 1) & (pred_base == 0)))
    fn_smote = int(np.sum((y_true == 1) & (pred_smote == 0)))
    fp_base = int(np.sum((y_true == 0) & (pred_base == 1)))
    fp_smote = int(np.sum((y_true == 0) & (pred_smote == 1)))

    correct_base = pred_base == y_true
    correct_smote = pred_smote == y_true
    only_base_correct = int(np.sum(correct_base & ~correct_smote))
    only_smote_correct = int(np.sum(~correct_base & correct_smote))

    discordant = only_base_correct + only_smote_correct
    mcnemar_p = (
        float(binomtest(min(only_base_correct, only_smote_correct), discordant, 0.5).pvalue)
        if discordant > 0
        else 1.0
    )

    return {
        "fn_baseline_tuned": fn_base,
        "fn_smotenc_tuned": fn_smote,
        "fn_diff_smote_minus_base": fn_smote - fn_base,
        "fp_baseline_tuned": fp_base,
        "fp_smotenc_tuned": fp_smote,
        "fp_diff_smote_minus_base": fp_smote - fp_base,
        "only_baseline_correct": only_base_correct,
        "only_smotenc_correct": only_smote_correct,
        "mcnemar_exact_p": mcnemar_p,
    }


def plot_calibration_by_centre(
    centre_probs: dict[str, dict[str, tuple[np.ndarray, np.ndarray]]],
    model_label: str,
    out_path: Path,
) -> None:
    """Save 2x2 calibration plots across the 4 held-out centres."""
    centres = ["cleveland", "hungarian", "switzerland", "va"]
    titles = {
        "cleveland": "Cleveland (n=303)",
        "hungarian": "Hungary (n=294)",
        "switzerland": "Switzerland (n=123, n_neg=8, descriptive)",
        "va": "VA Long Beach (n=200)",
    }

    fig, axes = plt.subplots(2, 2, figsize=(10, 8), sharex=True, sharey=True)
    for ax, centre in zip(axes.flat, centres):
        ax.plot([0, 1], [0, 1], "k--", linewidth=1, label="Perfect calibration")
        for arm_label, (y_true, y_prob) in centre_probs[centre].items():
            n_bins = 5 if centre == "switzerland" else 8
            frac_pos, mean_pred = calibration_curve(y_true, y_prob, n_bins=n_bins, strategy="quantile")
            brier = brier_score_loss(y_true, y_prob)
            ax.plot(mean_pred, frac_pos, marker="o", label=f"{arm_label} (Brier={brier:.3f})")
        ax.set_title(titles[centre], fontsize=10)
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.grid(alpha=0.3)
        ax.legend(fontsize=8, loc="upper left")

    fig.suptitle(f"Calibration Curves Across Held-Out Centres — {model_label}", fontsize=12)
    fig.supxlabel("Mean Predicted Probability")
    fig.supylabel("Observed Disease Frequency")
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)


def plot_roc_by_centre(
    centre_probs: dict[str, dict[str, tuple[np.ndarray, np.ndarray]]],
    model_label: str,
    out_path: Path,
) -> None:
    """Save 2x2 ROC curve plots across the 4 held-out centres."""
    centres = ["cleveland", "hungarian", "switzerland", "va"]
    fig, axes = plt.subplots(2, 2, figsize=(10, 8), sharex=True, sharey=True)
    for ax, centre in zip(axes.flat, centres):
        ax.plot([0, 1], [0, 1], "k--", linewidth=1)
        for arm_label, (y_true, y_prob) in centre_probs[centre].items():
            fpr, tpr, _ = roc_curve(y_true, y_prob)
            auc_val = roc_auc_score(y_true, y_prob)
            ax.plot(fpr, tpr, label=f"{arm_label} (AUC={auc_val:.3f})")
        ax.set_title(centre.capitalize(), fontsize=10)
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.grid(alpha=0.3)
        ax.legend(fontsize=8, loc="lower right")

    fig.suptitle(f"ROC Curves Across Held-Out Centres — {model_label}", fontsize=12)
    fig.supxlabel("False Positive Rate (1 - Specificity)")
    fig.supylabel("True Positive Rate (Sensitivity)")
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
