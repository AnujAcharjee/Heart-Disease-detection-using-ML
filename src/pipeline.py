"""Leakage-free preprocessing, SMOTENC resampling, model fitting, and OOF threshold selection."""

from dataclasses import dataclass
import numpy as np
import pandas as pd
from imblearn.over_sampling import SMOTENC
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier, VotingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.data import (
    BINARY_FEATURES,
    CATEGORICAL_INDICES,
    CONTINUOUS_FEATURES,
    FEATURE_COLUMNS,
    NOMINAL_FEATURES,
)

CONT_INDICES = [FEATURE_COLUMNS.index(c) for c in CONTINUOUS_FEATURES]
BIN_INDICES = [FEATURE_COLUMNS.index(c) for c in BINARY_FEATURES]
NOM_INDICES = [FEATURE_COLUMNS.index(c) for c in NOMINAL_FEATURES]


@dataclass
class FoldResult:
    """Outputs from one outer leave-one-centre-out fold for one model and resampling arm."""

    held_out_centre: str
    model_name: str
    use_smotenc: bool
    n_train_neg_before: int
    n_train_pos_before: int
    n_train_neg_after: int
    n_train_pos_after: int
    tuned_threshold: float
    oof_sensitivity_at_tuned: float
    oof_sensitivity_at_050: float
    chosen_c: float | None
    test_probs: np.ndarray


def _impute_train_eval(
    X_train: np.ndarray,
    X_eval: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Fit median/mode imputers strictly on X_train and transform X_train and X_eval."""
    X_tr = X_train.copy()
    X_ev = X_eval.copy()

    cont_imp = SimpleImputer(strategy="median")
    cat_imp = SimpleImputer(strategy="most_frequent")

    X_tr[:, CONT_INDICES] = cont_imp.fit_transform(X_tr[:, CONT_INDICES])
    X_ev[:, CONT_INDICES] = cont_imp.transform(X_ev[:, CONT_INDICES])

    X_tr[:, CATEGORICAL_INDICES] = cat_imp.fit_transform(X_tr[:, CATEGORICAL_INDICES])
    X_ev[:, CATEGORICAL_INDICES] = cat_imp.transform(X_ev[:, CATEGORICAL_INDICES])
    return X_tr, X_ev


def _maybe_smotenc(
    X_train_imp: np.ndarray,
    y_train: np.ndarray,
    use_smotenc: bool,
    random_state: int,
) -> tuple[np.ndarray, np.ndarray, tuple[int, int, int, int]]:
    """Apply 1:1 SMOTENC only when enabled and training classes are imbalanced."""
    neg_before = int(np.sum(y_train == 0))
    pos_before = int(np.sum(y_train == 1))

    if not use_smotenc or neg_before == pos_before:
        return X_train_imp, y_train, (neg_before, pos_before, neg_before, pos_before)

    resampler = SMOTENC(
        categorical_features=CATEGORICAL_INDICES,
        sampling_strategy=1.0,
        random_state=random_state,
    )
    X_res, y_res = resampler.fit_resample(X_train_imp, y_train)
    neg_after = int(np.sum(y_res == 0))
    pos_after = int(np.sum(y_res == 1))
    return X_res, y_res, (neg_before, pos_before, neg_after, pos_after)


def _encode_and_scale(
    X_train_res: np.ndarray,
    X_eval_imp: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Fit StandardScaler and OneHotEncoder on post-resampling training data only."""
    transformer = ColumnTransformer(
        transformers=[
            ("cont", StandardScaler(), CONT_INDICES),
            ("nom", OneHotEncoder(handle_unknown="ignore", sparse_output=False), NOM_INDICES),
            ("bin", "passthrough", BIN_INDICES),
        ],
        remainder="drop",
    )
    X_tr_enc = transformer.fit_transform(X_train_res)
    X_ev_enc = transformer.transform(X_eval_imp)
    return X_tr_enc, X_ev_enc


def _build_classifier(model_name: str, c_value: float, random_state: int):
    """Instantiate either Regularized Logistic Regression or compact Voting Ensemble."""
    if model_name == "logreg":
        return LogisticRegression(
            C=c_value,
            max_iter=2000,
            random_state=random_state,
        )
    if model_name == "voting":
        lr = LogisticRegression(
            C=1.0,
            max_iter=2000,
            random_state=random_state,
        )
        rf = RandomForestClassifier(
            n_estimators=200,
            max_depth=6,
            min_samples_leaf=5,
            random_state=random_state,
        )
        gb = GradientBoostingClassifier(
            n_estimators=100,
            learning_rate=0.05,
            max_depth=3,
            random_state=random_state,
        )
        return VotingClassifier(
            estimators=[("lr", lr), ("rf", rf), ("gb", gb)],
            voting="soft",
        )
    raise ValueError(f"Unknown model_name: {model_name}")


def _select_logreg_c(
    X_train: np.ndarray,
    y_train: np.ndarray,
    use_smotenc: bool,
    random_state: int,
) -> float:
    """Tune Logistic Regression C via nested 3-fold CV (minimizing log loss) inside training data."""
    candidates = [0.01, 0.1, 1.0, 10.0]
    skf = StratifiedKFold(n_splits=3, shuffle=True, random_state=random_state)
    best_c = 1.0
    best_loss = float("inf")

    for c_val in candidates:
        oof_probs = np.zeros(len(y_train), dtype=float)
        for tr_idx, val_idx in skf.split(X_train, y_train):
            X_tr_imp, X_val_imp = _impute_train_eval(X_train[tr_idx], X_train[val_idx])
            X_tr_res, y_tr_res, _ = _maybe_smotenc(
                X_tr_imp, y_train[tr_idx], use_smotenc, random_state
            )
            X_tr_enc, X_val_enc = _encode_and_scale(X_tr_res, X_val_imp)
            clf = _build_classifier("logreg", c_val, random_state)
            clf.fit(X_tr_enc, y_tr_res)
            oof_probs[val_idx] = clf.predict_proba(X_val_enc)[:, 1]

        eps = 1e-15
        p = np.clip(oof_probs, eps, 1.0 - eps)
        loss = float(-np.mean(y_train * np.log(p) + (1 - y_train) * np.log(1 - p)))
        if loss < best_loss:
            best_loss = loss
            best_c = c_val

    return best_c


def _fit_and_predict(
    X_train: np.ndarray,
    y_train: np.ndarray,
    X_eval: np.ndarray,
    model_name: str,
    use_smotenc: bool,
    random_state: int,
) -> tuple[np.ndarray, tuple[int, int, int, int], float | None]:
    """Run full leakage-free fit on X_train and return predicted probabilities on X_eval."""
    chosen_c: float | None = None
    if model_name == "logreg":
        chosen_c = _select_logreg_c(X_train, y_train, use_smotenc, random_state)

    X_tr_imp, X_ev_imp = _impute_train_eval(X_train, X_eval)
    X_tr_res, y_tr_res, counts = _maybe_smotenc(
        X_tr_imp, y_train, use_smotenc, random_state
    )
    X_tr_enc, X_ev_enc = _encode_and_scale(X_tr_res, X_ev_imp)

    clf = _build_classifier(model_name, chosen_c if chosen_c is not None else 1.0, random_state)
    clf.fit(X_tr_enc, y_tr_res)
    probs = clf.predict_proba(X_ev_enc)[:, 1]
    return probs, counts, chosen_c


def select_sensitivity_threshold(
    y_true: np.ndarray,
    y_prob: np.ndarray,
    target_sensitivity: float = 0.85,
) -> tuple[float, float]:
    """Pick highest threshold in [0.01, 0.99] achieving pooled sensitivity >= target."""
    grid = np.round(np.arange(0.01, 1.00, 0.01), 2)
    positives = y_true == 1
    n_pos = int(np.sum(positives))

    sensitivities = np.array([
        float(np.sum((y_prob >= t) & positives) / n_pos) for t in grid
    ])

    eligible = np.where(sensitivities >= target_sensitivity)[0]
    if len(eligible) > 0:
        idx = int(eligible[-1])  # highest threshold meeting target
    else:
        max_sens = np.max(sensitivities)
        idx = int(np.where(sensitivities == max_sens)[0][-1])

    return float(grid[idx]), float(sensitivities[idx])


def run_loco_fold(
    df: pd.DataFrame,
    held_out_centre: str,
    model_name: str,
    use_smotenc: bool,
    target_sensitivity: float = 0.85,
    random_state: int = 42,
) -> FoldResult:
    """Run one LOCO outer fold: inner 5-fold (centre, target)-stratified OOF tuning + final test."""
    dev_df = df[df["centre"] != held_out_centre].reset_index(drop=True)
    test_df = df[df["centre"] == held_out_centre].reset_index(drop=True)

    X_dev = dev_df[FEATURE_COLUMNS].to_numpy(dtype=float)
    y_dev = dev_df["target"].to_numpy(dtype=int)
    X_test = test_df[FEATURE_COLUMNS].to_numpy(dtype=float)

    strat_key = dev_df["centre"] + "_" + dev_df["target"].astype(str)
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=random_state)

    oof_probs = np.zeros(len(dev_df), dtype=float)
    for tr_idx, val_idx in skf.split(X_dev, strat_key):
        val_probs, _, _ = _fit_and_predict(
            X_dev[tr_idx],
            y_dev[tr_idx],
            X_dev[val_idx],
            model_name=model_name,
            use_smotenc=use_smotenc,
            random_state=random_state,
        )
        oof_probs[val_idx] = val_probs

    tuned_tau, oof_sens_tuned = select_sensitivity_threshold(
        y_dev, oof_probs, target_sensitivity=target_sensitivity
    )
    oof_sens_050 = float(np.sum((oof_probs >= 0.50) & (y_dev == 1)) / np.sum(y_dev == 1))

    test_probs, counts, chosen_c = _fit_and_predict(
        X_dev,
        y_dev,
        X_test,
        model_name=model_name,
        use_smotenc=use_smotenc,
        random_state=random_state,
    )

    return FoldResult(
        held_out_centre=held_out_centre,
        model_name=model_name,
        use_smotenc=use_smotenc,
        n_train_neg_before=counts[0],
        n_train_pos_before=counts[1],
        n_train_neg_after=counts[2],
        n_train_pos_after=counts[3],
        tuned_threshold=tuned_tau,
        oof_sensitivity_at_tuned=oof_sens_tuned,
        oof_sensitivity_at_050=oof_sens_050,
        chosen_c=chosen_c,
        test_probs=test_probs,
    )
