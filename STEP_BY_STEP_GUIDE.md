# Step-by-Step Guide to Completing Your Final-Year Project

**Project:** Heart Disease Detection Using Machine Learning  
**Who this guide is for:** You — written in plain English so you can understand every step, make informed decisions, and submit your BTech project with confidence, even if you are new to Machine Learning.

---

## 1. Where Your Project Stands Right Now

According to [research/STATUS.md](research/STATUS.md) and the workflow in [AGENTS.md](AGENTS.md):

- **Done — Literature Review ([literature-reviews/heart-disease-machine-learning.md](literature-reviews/heart-disease-machine-learning.md)):** The 5 reference papers in `reference-papers/` have been reviewed and compared.
- **Drafted (Needs Your Verification & Approval) — Research Gap ([research/research-gap.md](research/research-gap.md)):** A recommended research direction has been drafted, comparing **synthetic oversampling (SMOTE) vs. threshold adjustment across four UCI hospital cohorts**.
- **Not Started Yet:** Downloading/auditing the datasets (`datasets/`), locking in objectives & methodology, writing Python ML code (`src/`), running experiments (`experiments/`), collecting plots/tables (`results/`), and writing the final report/paper (`manuscript/`).

> **Important rule from [AGENTS.md](AGENTS.md):** Nothing moves forward into coding or implementation until the research gap is verified and you approve it.

---

## 2. Plain-English Cheat Sheet of ML Terms Used in Your Project

You do **not** need deep ML math to manage this project. Just keep these 7 ideas clear:

1. **Features (Predictors) & Target (Label):**  
   Each patient row has measurements like age, blood pressure, cholesterol, or ECG results (**features**). The model tries to predict the **target**: `0` (no heart disease) vs. `1` (heart disease present, combining UCI grades `1–4`).
2. **Train Set vs. Test Set (and Data Leakage):**  
   A model learns patterns from **training data** and is graded on **test data** it has never seen. If you clean outliers, fill missing values, or generate synthetic patients *before* splitting into train and test, test information leaks into training (**data leakage**), making accuracy look artificially high.
3. **Held-Out Centre Validation (Generalization):**  
   Instead of splitting one hospital randomly, you train on 3 hospitals (centres) and test on the 4th unseen hospital. This checks whether the model actually works on a new hospital's patients.
4. **Sensitivity vs. Specificity:**  
   - **Sensitivity (Recall):** Out of all patients who *actually have* heart disease, how many did the model catch? (Missing a sick patient = **False Negative**.)  
   - **Specificity:** Out of all healthy patients, how many did the model correctly clear? (Flagging a healthy person = **False Positive**.)
5. **Predicted Probability & Decision Threshold:**  
   Most ML classifiers first output a risk score between `0.00` and `1.00` (for example, `0.62` = 62% estimated risk). By default, if score ≥ `0.50`, the model predicts "Disease". **Threshold adjustment** simply means changing that cutoff (e.g., to `0.35` or `0.60`) using training data so you catch more cases without changing the model itself.
6. **Oversampling / SMOTE:**  
   When one class has fewer patients than the other, **SMOTE** creates artificial ("synthetic") training rows for the smaller class. One reference paper (Uddin et al.) reported accuracy jumping from `90.41%` to `98.63%` after SMOTE—your proposed gap asks whether that gain still holds on unseen hospitals, or whether simply moving the decision threshold achieves the same detection fairly.
7. **Calibration & Brier Score:**  
   If a model predicts 70% risk for 100 patients, roughly 70 of them should actually have heart disease. **Calibration plots** and **Brier score** measure whether the model's probabilities are trustworthy—not just whether its Yes/No accuracy looks high.

---

## 3. What You Must Do FIRST (Before Anything Else)

Do these **three checks in order** to find out whether the proposed research gap in [research/research-gap.md](research/research-gap.md) is genuinely workable for your submission.

### Step 1A — Download & Audit the 4 UCI Heart Disease Files (Do This Today)
Right now, `datasets/` does not have the data yet. Before writing any proposal or methodology, check the real numbers in the four UCI cohorts (**Cleveland, Hungary, Switzerland, VA Long Beach**):

- **What to check:**
  1. How many total rows and how many `disease (1–4)` vs. `no disease (0)` rows are in each of the 4 files? *(Is there actually class imbalance, and are any negative/positive counts too small? For example, published work already notes Switzerland has only 8 disease-negative patients.)*
  2. Which clinical features are missing in which hospital? *(For example, specialist tests like fluoroscopy `ca` or thallium `thal` may be mostly missing outside Cleveland.)*
  3. Are there duplicate rows within or across files, or unusual/impossible values?
- **Why this comes first:** If missing features or tiny class counts make 4-centre testing impossible, you find out immediately—not after weeks of writing.
- **How to do it:** Ask your AI assistant:  
  > *"Help me get the 4 original UCI Heart Disease cohort files into `datasets/` and run a Python audit script to check row counts, class balance, missing features, and duplicates per centre."*

### Step 1B — Verify Novelty Against Existing Papers
Section 5 of [research/research-gap.md](research/research-gap.md) already found close existing papers (such as Sweileh & Owda 2026 on 4 UCI cohorts, and Van den Goorbergh et al. 2022 / Carriero et al. 2025 on rebalancing vs. threshold moving) and warns that a quick search cannot prove full novelty.

- **What to do:**
  1. Ask your AI assistant (or search Google Scholar / IEEE Xplore / PubMed yourself) to inspect those closest papers and search terms like `"UCI heart disease" "SMOTE" "threshold" "external validation"` or `"leave-one-center-out"`.
  2. Confirm whether any published paper *already* tests **training-only oversampling vs. sensitivity-matched threshold tuning across all 4 UCI centres with calibration**.
  3. Make sure you frame your claim honestly: *"a controlled empirical evaluation and extension"*, **not** *"the first-ever ML heart disease model"*.

### Step 1C — Confirm With Your Project Supervisor / Guide
Show your guide the 1-page summary in [research/research-gap.md](research/research-gap.md) and verify two things:
1. Is a **controlled empirical benchmark/comparison study** (using Logistic Regression + one compact Voting Ensemble on CPU) acceptable for your BTech project and paper requirement?
2. Is a **negative or neutral finding** acceptable? *(For example, if your experiments prove that simple threshold tuning matches SMOTE without synthetic data, that is a valid, strong scientific finding—make sure your guide agrees.)*

---

## 4. Full Roadmap From Approval to Submission

Once Steps 1A–1C confirm the gap is solid, follow these phases in order (matching [AGENTS.md](AGENTS.md)):

### Phase 1 — Approve the Research Gap *(Checkpoint 1)*
- **Your action:** Confirm in chat that you approve the gap (or request adjustments based on Step 1A–1C).
- **Result:** Update [research/STATUS.md](research/STATUS.md) from `Pending Approval` to `Approved`.

### Phase 2 — Define Problem, Objectives, Questions & Scope *(Phases 4–7 in AGENTS.md)*
- **What gets written (in `research/`):**
  - Clear **Problem Statement** (why single-split SMOTE accuracy cannot be trusted across hospitals).
  - **Aim & 3–4 Measurable Objectives** (e.g., Objective 1: audit & standardize 4 cohorts; Objective 2: build leakage-free cross-centre pipeline; Objective 3: compare oversampling vs. threshold tuning on errors & calibration; Objective 4: report site-by-site uncertainty).
  - **Research Questions** (what exact questions your tables/plots will answer).
  - **Scope, Assumptions & Exclusions** (CPU-only, publicly available UCI data, academic prototype—**not** a clinically validated diagnostic tool).
- **Your action:** Read and approve the objectives so you can explain them easily in your project review/presentation.

### Phase 3 — Design the Experimental Methodology *(Phase 8 in AGENTS.md — Checkpoint 2)*
- **What gets designed before writing model code:**
  - Exact common feature set across the 4 centres (decided from Step 1A's audit).
  - Two clean, CPU-friendly models: **Regularized Logistic Regression** (simple baseline) and **one compact Voting Ensemble** (or similar lightweight ensemble).
  - Four fair conditions tested on the **exact same held-out hospital patients**:
    1. No oversampling + default `0.50` threshold
    2. No oversampling + threshold tuned on training centres
    3. Training-only oversampling (categorical-aware SMOTE) + default `0.50` threshold
    4. Training-only oversampling + threshold tuned on training centres
  - Metrics per centre: Confusion counts (TP, FP, FN, TN), Sensitivity, Specificity, ROC AUC, Calibration curve + Brier score.
- **Your action:** Explicitly approve the methodology before moving to Python implementation.

### Phase 4 — Implementation & Experiments *(Phases 9–10 in AGENTS.md)*
- **What gets built:**
  - Clean, modular Python scripts in `src/` (data loading, preprocessing inside training folds only, model training, threshold tuning, calibration & evaluation).
  - Reproducible experiment runner in `experiments/` with fixed random seeds.
  - Real outputs saved in `results/` (CSV metric tables, confusion matrices, calibration plots, ROC curves).
- **Your action:** Run the verification checks / review the generated tables and plots with your AI assistant so you understand what every chart shows.

### Phase 5 — Manuscript / Project Report & Viva Prep *(Phases 11–12 in AGENTS.md)*
- **What gets written (in `manuscript/`):**
  - Full academic paper / thesis sections: Abstract, Introduction, Literature Review, Methodology, Experimental Results, Discussion & Limitations, Conclusion, References.
  - Every number in the text must match the saved files in `results/` directly.
  - Refine writing quality using the `humanizer` workflow without altering numbers, citations, or technical meaning.
- **Your action:**
  - Review the draft and prepare a 5-minute viva summary covering:
    1. What the 5 reference papers did and missed.
    2. Why you held out entire hospitals instead of using one random split.
    3. What changed (or didn't change) between SMOTE and threshold adjustment.
    4. Why your system is an academic research prototype and what its limitations are (e.g., small negative count in Switzerland, historical cohorts).

---

## 5. Quick Copy-Paste Prompts You Can Use Here

When you're ready for each stage, you can send one of these prompts:

- **To start Step 1A (Right Now):**  
  > *"Let's do Step 1A: fetch or verify the 4 UCI Heart Disease cohort files in `datasets/` and run a data audit (counts, class balance, missing values, duplicates)."*
- **To do Step 1B (Novelty check):**  
  > *"Run a deeper literature check on the closest papers in `research/research-gap.md` (§5) and summarize clearly whether any study already covers our exact 4-centre oversampling vs. threshold + calibration comparison."*
- **After you approve the gap (Step 2 & Phase 2):**  
  > *"I approve the recommended research gap. Update `research/STATUS.md` and draft the Problem Statement, Aim, Objectives, Research Questions, and Scope."*
- **Before coding (Phase 3):**  
  > *"Draft the detailed experimental methodology in `research/` for my approval before we write code."*

---

## 6. Golden Rules to Keep Your Project Safe

1. **Never fabricate numbers or citations:** Every metric in your report must come directly from scripts run in `experiments/` and saved in `results/`.
2. **Keep raw data untouched:** Never overwrite raw files in `datasets/` or original PDFs in `reference-papers/`.
3. **Avoid data leakage:** Scaling, missing-value imputation, feature selection, oversampling, and threshold tuning must **only** touch the training centres—never the held-out test centre.
4. **Stay honest about clinical limits:** Always present your work as an **academic ML research prototype**, never as a hospital-ready medical diagnostic tool.
