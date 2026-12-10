"""Data loading and standardization for the four UCI Heart Disease cohorts."""

from pathlib import Path
import numpy as np
import pandas as pd

COHORT_FILES: dict[str, str] = {
    "cleveland": "processed.cleveland.data",
    "hungarian": "processed.hungarian.data",
    "switzerland": "processed.switzerland.data",
    "va": "processed.va.data",
}

RAW_COLUMNS: list[str] = [
    "age",
    "sex",
    "cp",
    "trestbps",
    "chol",
    "fbs",
    "restecg",
    "thalach",
    "exang",
    "oldpeak",
    "slope",
    "ca",
    "thal",
    "num",
]

CONTINUOUS_FEATURES: list[str] = ["age", "trestbps", "thalach", "oldpeak"]
BINARY_FEATURES: list[str] = ["sex", "fbs", "exang"]
NOMINAL_FEATURES: list[str] = ["cp", "restecg", "slope"]
CATEGORICAL_FEATURES: list[str] = BINARY_FEATURES + NOMINAL_FEATURES

# Prespecified 10 common clinical predictors (excludes ca, thal, chol per methodology.md)
FEATURE_COLUMNS: list[str] = [
    "age",
    "sex",
    "cp",
    "trestbps",
    "fbs",
    "restecg",
    "thalach",
    "exang",
    "oldpeak",
    "slope",
]

CATEGORICAL_INDICES: list[int] = [
    idx for idx, col in enumerate(FEATURE_COLUMNS) if col in CATEGORICAL_FEATURES
]


def load_cohort_data(
    data_dir: Path | str = Path("datasets/raw"),
    drop_within_duplicates: bool = False,
) -> pd.DataFrame:
    """Load and standardize the four processed UCI Heart Disease cohorts.

    Returns a DataFrame with columns: ``centre``, ``target``, and ``FEATURE_COLUMNS``.
    Missing tokens (``?``, ``-9``, ``-9.0``) and physiologically invalid
    ``trestbps <= 0`` are converted to ``NaN``. Negative ``oldpeak`` values are
    retained as valid continuous ST-shift measurements.
    """
    base_dir = Path(data_dir)
    frames: list[pd.DataFrame] = []

    for centre, filename in COHORT_FILES.items():
        path = base_dir / filename
        if not path.exists():
            raise FileNotFoundError(f"Missing cohort file: {path}")

        df = pd.read_csv(
            path,
            header=None,
            names=RAW_COLUMNS,
            na_values=["?", "-9", "-9.0", ""],
            skipinitialspace=True,
        )
        for col in RAW_COLUMNS:
            df[col] = pd.to_numeric(df[col], errors="coerce")

        df["centre"] = centre
        if drop_within_duplicates:
            df = df.drop_duplicates(subset=RAW_COLUMNS, keep="first")

        # Recode impossible resting blood pressure <= 0 as missing
        df.loc[df["trestbps"] <= 0, "trestbps"] = np.nan

        df["target"] = (df["num"] > 0).astype(int)
        frames.append(df[["centre", "target"] + FEATURE_COLUMNS])

    combined = pd.concat(frames, ignore_index=True)
    return combined
