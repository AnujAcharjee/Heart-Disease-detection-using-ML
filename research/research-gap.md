# Research Gap Analysis

**Proposed title — Oversampling versus threshold adjustment for coronary artery disease detection across four UCI cohorts**

## 1. Research context

The five supplied studies classify existing disease from tabular patient records. The proposed study concerns diagnostic classification among historical patients referred for assessment. Its central decision is whether to change the training data or the score threshold used to flag a patient. Both can change how many cases are detected, but they can have different effects on false alarms and on the reliability of predicted probabilities.

## 2. Literature evidence

The most direct motivation comes from Uddin et al. Their voting ensemble rose from 90.41% to 98.63% accuracy after SMOTE on a 73-record Cleveland test set, an improvement from 66 to 72 correct classifications. Their four-fold mean was 96.23%. Navita et al. also report an improvement, but they changed balancing and feature selection together. Neither comparison establishes what oversampling contributes beyond adjusting the threshold of the original model on development data. [4, Tables 6–7; 5, Tables 8–10]

## 3. Consolidated research limitations

Uddin et al. explicitly acknowledge their small cohort and the need for independent validation. Navita et al. identify their reliance on secondary data. Three additional limitations emerge from the review: models can trade sensitivity for accuracy [3], multiple preprocessing changes can obscure which step helped [2, 4], and headline metrics can be difficult to reconcile without a common test denominator [1, 2, 4]. These observations motivate measuring patient-level errors on identical test records.

## 4. Candidate research gaps

1. **Balancing versus threshold adjustment across centres.** Test whether synthetic oversampling improves detection at a new centre after the original model has been allowed to tune its threshold. Deliver paired error counts and probability-calibration results by centre. Prior work partially addresses this question. [3–5, 7–10]
2. **Effect of excluding unusual patients.** Compare fixed training-only outlier filtering with retaining all plausible records, then test both models on every eligible patient at a held-out centre. Report how many diseased patients are flagged as unusual and whether their false-negative rate changes. The supplied studies motivate this audit, but sparse subgroups may make effect estimates imprecise. Prior work already uses outlier exclusion. [2, 3, 5, 11]
3. **Dependence on specialist tests.** Compare models using common measurements against ones that add exercise or imaging variables. Use identical patients, record test availability by centre, and compare discrimination and calibration. Closely related feature-removal comparisons already exist, making this a feasible replication or secondary analysis. [1, 5, 7, 12]

## 5. Research novelty verification

Targeted web searches on 10 December 2026 covered published studies, the UCI catalogue and public replication reports. Search terms included “UCI heart disease SMOTE threshold adjustment same sensitivity four centers”, “outlier removal external validation Cleveland false negatives” and “coronary artery disease missing features thallium fluoroscopy external validation”.

Ojeda et al. evaluated calibration with three external cohorts. Sweileh and Owda evaluated an ensemble with each of the four UCI centres held out, using a fixed threshold of 0.50. Cross-centre ensemble evaluation is therefore already addressed. Van den Goorbergh et al. found that threshold adjustment can produce similar sensitivity/specificity changes to rebalancing in logistic regression. Carriero et al. extended the calibration question to other learners. These findings support a focused replication and extension: examine the interaction between training-only oversampling, a fairly tuned comparator, and between-centre changes on this particular benchmark. A targeted search cannot establish publication novelty. [7–10]

A follow-up search for “heart disease threshold moving SMOTE” and “UCI heart disease oversampling threshold-moving” found two closer precedents. Santos-Rodríguez et al. directly compared oversampling with threshold moving on 303 UCI heart-disease records using ten-fold cross-validation. RAVE-HD compared SMOTE with F1-tuned threshold moving using BRFSS-derived heart-disease survey data. The sources reviewed provide direct precedent for the comparison. The search did not identify a study combining training-only synthetic oversampling, thresholds tuned to the same sensitivity target on development data, and testing on each of the four held-out UCI centres with site-level probability calibration. That narrower scope remains a proposed empirical extension. [8, 13, 14]

**Focused check, 10 December 2026.** Web and academic searches combined UCI, Cleveland, Hungary, Switzerland and Long Beach with “internal external validation”, “threshold moving”, “matched sensitivity”, “SMOTE” and “Brier”. Manik compared logistic regression and boosting with resting and exercise-augmented predictors on the same 920 records, testing each hospital in turn and reporting site-level Brier scores and calibration plots [15, §3 and Fig. 2]. Sweileh and Owda also published the per-centre confusion counts at 0.50 [8, Table 16]. Gedik assessed calibration with pooled nested cross-validation and cost-sensitive learning [16, §§2.5–2.6]. These studies establish precedent for nearly all the evaluation components. The targeted search found no publication testing the incremental value of categorical-aware oversampling against a baseline tuned to the same development sensitivity in this four-cohort design. This is an empirical replication and extension. The search did not exhaust subscription indexes, conference proceedings or citation chains.

## 6. Feasibility

UCI lists four separate processed files for Cleveland, Hungary, Switzerland and VA Long Beach. Across the four cohorts, published work reports 920 records. The cohort can therefore be kept as a split identifier while excluding it from model inputs. A regularized logistic model and a small voting ensemble fit the project's CPU constraint. Before fixing predictors, audit coding, impossible values, duplicates, missingness and positive/negative counts by centre. Use original centre files to retain provenance. [6–8]

The [audit](data-audit.md) and a recount of the original processed files show what balancing to parity would actually do on the final three-centre training set. Counts below retain all 920 rows. Counts within inner training folds can differ.

| Held-out cohort | Development positive | Development negative | Synthetic records to reach parity |
| --- | ---: | ---: | --- |
| Cleveland | 370 | 247 | 123 negative |
| Hungary | 403 | 223 | 180 negative |
| Switzerland | 394 | 403 | 9 positive |
| VA Long Beach | 360 | 360 | 0 |

The experiment tests a policy of balancing whichever class is less frequent in training. Its strongest interventions generate disease-negative records. The balanced VA development set offers a check on the final fit when predictors, hyperparameters and random seeds are identical. Inner-fold resampling can still change the selected threshold or hyperparameters. Prespecify duplicate handling, the sampling rule, and how achieved development sensitivity is calculated and weighted across centres. Record the realized class counts in every fit.

## 7. Comparative evaluation matrix

Judgment scores use a 1–5 scale. Weights are evidence 25%, significance 20%, feasibility 20%, data 15%, measurability 10% and contribution 10%. Scores express project suitability.

| Candidate | Evidence | Significance | Feasibility | Data | Measurement | Contribution | Weighted /5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Balancing vs threshold | 5, direct ablation in [5] | 5, error and probability trade-offs | 4, nested tuning needed | 5, four files | 5, paired predictions | 3, prior methodological work | 4.60 |
| Outlier exclusion | 4, three papers alter records | 4, risk of missed cases | 4, fixed filtering is tractable | 4, sparse tails | 3, few flagged test cases | 3, limited novelty check | 3.80 |
| Specialist-test dependence | 4, documented missingness | 4, test availability changes use | 4, paired feature sets feasible | 3, tests missing by centre | 4, paired comparisons | 2, close replication exists | 3.65 |

## 8. Recommended research gap

Choose the first scope. It gives a direct test of the largest within-model gain in the five papers, and a useful outcome even if the simple comparator performs equally well. The second and third scopes can stand alone. Adding both to the primary study would make its central result harder to interpret.

## 9. Formal research gap statement

Existing studies have examined oversampling versus threshold adjustment and have measured prediction errors and calibration across the four UCI coronary disease cohorts. The publications identified leave open whether training-fold class balancing changes missed cases and false positives at an unseen centre when both models target the same development sensitivity, and how their probability accuracy and calibration compare on those patients. [7–10, 13–15]

## 10. Proposed research direction

- **Data and outcome.** Use the four original UCI cohorts and classify the recorded angiographic disease label as absent (0) or present (1–4). Retain the natural disease frequency in each test centre. [6]
- **Controlled comparison.** Begin with regularized logistic regression. Repeat the same comparison with one compact ensemble if feasible. For each classifier, cross training with or without synthetic oversampling against a fixed 0.50 or development-tuned decision threshold. The resulting four conditions distinguish a training-data effect from a threshold effect. Use a categorical-aware resampler for mixed clinical predictors.
- **Fair validation.** Hold one centre out at a time. Fit imputation, encoding, resampling and threshold selection inside development data. Use the same predefined sensitivity target for both tuned conditions and target it using out-of-fold predictions from training centres. Freeze thresholds before testing. Report achieved sensitivity at the test centre even when the training target is missed.
- **Evaluation.** For each centre report eligible cases, false negatives, false positives, sensitivity and specificity with intervals. Compare the models on the same patients. Add ROC AUC for ranking and a calibration plot plus Brier score for probability accuracy. A threshold changes predicted labels but leaves the same fitted model's probabilities and ranking intact. Show centre-level results before any average.
- **Deliverable.** A reproducible benchmark and an account of when oversampling helps, when moving the threshold achieves comparable detection, and how much uncertainty surrounds either conclusion. A new model architecture and clinical deployment fall outside this proposed scope.

## 11. Research traceability matrix

| Source | Finding or limitation | Consequence for the proposed study |
| --- | --- | --- |
| Mohan [1], Table 3 and abstract | Hybrid accuracy differs between the table and abstract | Publish confusion counts and exact denominators |
| Bharti [2], Table 3 | Listed deep-learning accuracy exceeds both sensitivity and specificity | Generate all metrics from the same saved predictions per centre |
| Islam [3], Table 3 | The stack leads in accuracy, while random forest has higher sensitivity | Compare missed cases and false positives at frozen thresholds |
| Navita [4], Tables 6–7 | Balancing and feature selection change together | Hold predictors and evaluation records fixed across conditions |
| Uddin [5], Tables 8–10 | SMOTE gain on 73 test records, external validation remains open | Retest the balancing contrast at each unseen centre |

## 12. Limitations and uncertainties

These are historical referral cohorts. Site differences combine prevalence, referral patterns and measurement availability. Differences between sites cannot be attributed solely to geography. In the published Swiss cohort only eight patients were disease-negative, so one additional false positive changes specificity by 12.5 percentage points. Calibration and operating-point estimates at small sites need uncertainty intervals and restrained interpretation. This scope can support a final-year empirical study; wider novelty and clinical usefulness remain open. [7, 8]

## 13. References

The [five-paper literature review](../literature-reviews/heart-disease-machine-learning.md) includes full bibliographic entries and page-level citations.

- [1] Mohan et al. (2019), [hybrid random forest and linear model](https://doi.org/10.1109/ACCESS.2019.2923707).
- [2] Bharti et al. (2021), [machine learning and deep learning comparison](https://doi.org/10.1155/2021/8387680).
- [3] Islam et al. (2023), [stacked ensemble preprint](https://arxiv.org/abs/2304.06015).
- [4] Navita et al. (2025), [hybrid model with feature selection and balancing](https://doi.org/10.1007/s44196-025-00771-1).
- [5] Uddin et al. (2026), [explainable ensemble with data balancing](https://doi.org/10.1007/s10791-026-09930-0).
- [6] UCI Machine Learning Repository, [Heart Disease dataset and files](https://archive.ics.uci.edu/dataset/45/heart+disease).
- [7] Ojeda et al. (2023), [calibration comparison, §2.4.2](https://doi.org/10.1002/sim.9921).
- [8] Sweileh and Owda (2026), [cross-cohort voting ensemble, §4.4](https://doi.org/10.3390/ai7120499).
- [9] Van den Goorbergh et al. (2022), [imbalance correction and thresholds in logistic regression](https://pmc.ncbi.nlm.nih.gov/articles/PMC9382395/).
- [10] Carriero et al. (2025), [imbalance corrections across machine-learning models](https://doi.org/10.1002/sim.10320).
- [11] [Deep learning models for predicting heart disease risk using the UCI database](https://pmc.ncbi.nlm.nih.gov/articles/PMC12816779/), exclusion criteria and preprocessing.
- [12] A. Bagale, [public four-hospital reanalysis with reduced predictors](https://github.com/anupbagale/Heart_disease_prediction/blob/main/docs/report.md), supplementary non-peer-reviewed evidence.
- [13] R. Santos-Rodríguez et al. (2009), *Cost-sensitive learning based on Bregman divergences*, [journal article, §5 and Tables 1–3](https://link.springer.com/content/pdf/10.1007/s10994-009-5132-8.pdf#page=12).
- [14] *RAVE-HD: A Novel Sequential Deep Learning Approach for Heart Disease Risk Prediction in e-Healthcare* (2025), [dataset and imbalance-method comparison, Table 5](https://www.mdpi.com/2075-4418/15/22/2866).
- [15] M. M. T. G. Manik (2023), [Cross Hospital Validation of Machine Learning for Angiographic Coronary Artery Disease](https://doi.org/10.58812/esiscs.v1i01.1323).
- [16] N. Gedik (2026), [Leakage-free evaluation of heart disease prediction models under nested cross-validation](https://doi.org/10.1038/s41598-026-56565-8).
