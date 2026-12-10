# Heart Disease Detection Using Machine Learning

## Repository Structure

| Path | Purpose |
| --- | --- |
| [src/](src/) | Reusable Python modules (`data.py` loading/cleaning, `pipeline.py` leakage-free LOCO + SMOTENC + threshold tuning, `evaluate.py` Wilson/bootstrap CIs, McNemar test, and plots) |
| [experiments/](experiments/) | Main experiment runner ([run_loco.py](experiments/run_loco.py)) executing the primary `n = 920` benchmark and `n = 918` duplicate-exclusion check |
| [datasets/raw/](datasets/raw/) | Original UCI Heart Disease processed cohort files (`processed.*.data`) and documentation (`heart-disease.names`) |
| [results/](results/) | Generated CSV tables (`metrics_by_centre.csv`, `fold_counts.csv`, `paired_errors.csv`, sensitivity CSVs) and PNG calibration/ROC plots |
| [7thSemProjectReport/](7thSemProjectReport/) | Complete LaTeX source (`main.tex`, `references.bib`, `chapters/`, `images/`) and compiled synopsis PDF ([main.pdf](7thSemProjectReport/main.pdf)) |
| [manuscript/](manuscript/) | Compiled synopsis PDF ([synopsis.pdf](manuscript/synopsis.pdf)) |
| [research/](research/) | Research documentation: [data-audit.md](research/data-audit.md), [research-gap.md](research/research-gap.md), [comparison-precedents.md](research/comparison-precedents.md), [problem-and-objectives.md](research/problem-and-objectives.md), and [methodology.md](research/methodology.md) |
| [literature-reviews/](literature-reviews/) | Narrative review of the five primary studies ([heart-disease-machine-learning.md](literature-reviews/heart-disease-machine-learning.md)) |
| [reference-papers/](reference-papers/) | Five primary reference PDFs used as the starting literature base |
| [requirements.txt](requirements.txt) | Python dependencies (`numpy`, `pandas`, `scikit-learn`, `imbalanced-learn`, `matplotlib`, `scipy`) |

---

## Running the Experiments

```powershell
# 1. Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run all 4 Leave-One-Centre-Out folds and generate results/
python experiments\run_loco.py
```

All tables and figures are written to `results/`.

---
