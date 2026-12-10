# Heart disease detection with machine learning — a review of five studies

## What the five studies establish

Combining models improved accuracy over at least one simpler comparator in several studies. The clearest evidence comes from comparisons made on the same patients within a paper. The studies used different patient subsets, feature sets and validation procedures, and several drew on the same underlying heart-disease databases. Their headline percentages therefore cannot establish which model would perform best at a new hospital. All five studied classification of an existing disease label. None evaluated the prospective prediction of a future cardiovascular event. [1]–[5]

## Scope and selection

This narrative review covers all five full-text PDFs supplied in `reference-papers/`, dated 2019–2026. The collection contains four journal articles and one supplied arXiv manuscript. For each, I extracted the cohort, outcome, preprocessing order, validation design, within-study comparator and reported metrics. Page references below count from the first page of each PDF. A targeted search for external validation and calibration on the Cleveland data identified two additional studies used only to assess the proposed research direction. Selection from a project folder limits conclusions about the wider field.

## Evidence from each paper

**[1] Mohan, Thirumalai and Srivastava (2019).** The authors removed six incomplete Cleveland records from 303 and converted the original severity label to disease present or absent. They partitioned records using decision-tree rules and combined a random forest with a linear model (HRFLM). Table 3 reports 88.4% accuracy for HRFLM and 86.1% for random forest alone, a 2.3 percentage-point gain. It also reports 92.8% sensitivity and 82.6% specificity for the hybrid. The abstract gives 88.7% accuracy. The table supports a within-study benefit, but the exact headline figure and independent test denominator are unclear. The 297 retained records should not be described as an independent test set. [Abstract, §§III, V–VII, Table 3, PDF pp. 1, 4, 6, 8–10](https://doi.org/10.1109/ACCESS.2019.2923707)

**[2] Bharti et al. (2021).** This study compared three preprocessing approaches on UCI heart-disease data, including robust scaling, feature selection and Isolation Forest outlier handling. The neural network used dense layers of 128, 64 and 32 units with dropout. Table 3 lists 94.2% accuracy for deep learning and 84.8% for k-nearest neighbours. There is an important reporting problem. The same deep-learning row gives 82.3% sensitivity and 83.1% specificity. On one binary test set, accuracy is a prevalence-weighted average of those two rates and must fall between them. Separate evaluations could explain the figures, but the table does not identify such a distinction. The exact evaluation denominator is also unclear. Use this study to motivate preprocessing comparisons and retain the uncertainty around its reported advantage. [§§3–4, Table 3, PDF pp. 3–9](https://doi.org/10.1155/2021/8387680)

**[3] Islam et al. (2023).** The supplied preprint describes 1,190 records with 11 predictors, attributed to Statlog, Cleveland and Hungary. The authors removed outliers with a z-score procedure, used an 80/20 train/test split and described cross-validation during model development. Their stack combined nine learners. Table 3 reports 91.06% accuracy, 93.50% sensitivity, 88.39% specificity and an F1 score of 0.9163. XGBoost reached 89.79% accuracy on the same comparison, leaving a 1.28 percentage-point advantage using the unrounded values. Random forest alone had higher sensitivity (94.31%), so the stack did not improve every outcome. The workflow places outlier handling before the split. The description does not establish that every learned preprocessing step and meta-learner input was fitted out of fold. The authors propose evaluation on larger medical datasets. [§§3–5, Table 3, PDF pp. 6, 9–12](https://arxiv.org/abs/2304.06015)

**[4] Navita et al. (2025).** The authors used an IEEE DataPort compilation of 1,190 records with 11 clinical predictors. They combined synthetic oversampling and neighbour-based cleaning (SMOTE–ENN), chi-square selection of five features and a stack of random forest, k-nearest neighbours and AdaBoost with logistic regression as the meta-learner. They describe a 70/30 split and ten-fold tuning. Accuracy rose from 94.74% for base stacking to 97.8% for the full pipeline, with reported ROC AUC of 0.986. The 3.06-point difference combines feature selection and balancing. Section 4 describes both steps before partitioning the data, leaving a risk that test information influenced model development. Table 7 also lists sensitivity of 96.15% and specificity of 96.75%, both below its accuracy of 97.8%. Those three numbers require clarification about denominators or averaging before reuse. The authors acknowledge the limits of a secondary dataset. [§§3–4, 6, Tables 6–7, PDF pp. 5–8, 12–17](https://doi.org/10.1007/s44196-025-00771-1)

**[5] Uddin et al. (2026).** Starting with 303 Cleveland records, the authors removed nine outliers, selected nine of 13 predictors using XGBoost and allocated 221 records to training and 73 to testing. They compared balancing methods on the training data and combined random forest, logistic regression and AdaBoost by voting. With SMOTE, the selected ensemble reached 98.63% accuracy (72/73 correct), F1 of 98.46% and ROC AUC of 0.9913. Without balancing, the same ensemble scored 90.41%. Table 9 reports mean four-fold accuracy of 96.23% and mean ROC AUC of 0.9742. These estimates answer different questions. The authors also used SHAP and LIME to explain model outputs and explicitly identify the small cohort and lack of independent validation as limitations. [§§3.2–3.5, 4.3–4.7, 6, Tables 2–4, 8–10, PDF pp. 10–15, 21–27, 30–31](https://doi.org/10.1007/s10791-026-09930-0)

## Comparative literature survey

| Study | Evaluation data or design | Within-study accuracy comparison | Main constraint |
| --- | --- | --- | --- |
| Mohan [1] | Cleveland, 297 complete records | RF 86.1% → hybrid 88.4% in Table 3 | Abstract reports 88.7% |
| Bharti [2] | UCI data, evaluation denominator unclear | KNN 84.8% → neural network 94.2% | Deep-learning metrics cannot all describe one binary test set |
| Islam [3] | 1,190 records, 80/20 split | XGBoost 89.79% → stack 91.06% | Modest gain, with higher sensitivity from RF alone |
| Navita [4] | 1,190 records, 70/30 split, ten-fold tuning | Base stack 94.74% → full pipeline 97.8% | Multiple changes and uncertain resampling order |
| Uddin [5] | 73 test records, separate four-fold results | Same vote 90.41% → 98.63% with SMOTE | One test error, four-fold mean 96.23% |

## What explains the differences?

**Patient selection matters as much as algorithm choice.** Mohan removed records with missing values. Uddin removed nine outliers, seven from one class and two from the other. Even two analyses beginning with 303 Cleveland records therefore evaluated different patient groups. Islam and Navita each report 1,190 records with 11 predictors and overlapping source names. Without a patient-level provenance check, these two papers cannot be counted as independent replications. [1, 3–5]

**The strongest comparisons change one thing at a time.** Uddin’s balancing comparison holds the voting ensemble fixed. Navita’s strongest comparison changes both balancing and feature selection. Islam makes another trade-off visible by reporting sensitivity alongside accuracy. These distinctions affect which result a student team can reproduce and which design decision the result can support. The five papers do not supply a common runtime benchmark or evaluate every method on identical folds, so the extra computational cost of stacking or deep learning cannot be weighed reliably against its gain across studies. [1–5]

**Explanation and generalization answer different questions.** Uddin shows how particular inputs contributed to model outputs. This helps a reader inspect predictions, but it does not measure whether those predictions remain accurate or well calibrated at another centre. Feature availability also matters. For example, Uddin’s selected predictors include the number of vessels visualized by fluoroscopy. A model that uses this measurement addresses a different point in care from a screening model restricted to routinely available variables. [5, §§3.3, 4.7]

## Candidate research directions

**First priority for this project — test whether an ensemble retains its advantage at an unseen centre.** A feasible CPU-based study could compare regularized logistic regression with one compact ensemble using the same patients and predictors. Reserve a source centre before preprocessing, check for repeated records across sources, and fit imputation, selection, resampling and tuning only on training folds. Report per-centre sensitivity, specificity, ROC AUC and calibration with uncertainty intervals. This design would distinguish a genuine gain from sensitivity to the patient mix. Feasibility depends on access to centre identifiers and sufficiently complete common predictors. [1, 3–5]

**Alternative — isolate the contribution of balancing.** On the same untouched test patients, compare no balancing, class weighting and SMOTE with a fixed predictor set and classifier. Measure changes in false positives, false negatives and calibration. This narrower question follows directly from the combined intervention in [4] and the large holdout difference in [5].

**Novelty check.** External testing on these cohorts already exists. Detrano et al. applied a Cleveland-derived model to three other centres, and Ojeda et al. compared calibration approaches using 617 external patients. A defensible contribution would be a reproducible evaluation of a specified modern ensemble and its balancing choices under site shift. A broader search and a cohort-provenance check are needed before claiming novelty. The proposed direction awaits project approval. [Detrano et al., 1989](https://pubmed.ncbi.nlm.nih.gov/2756873/) · [Ojeda et al., 2023, §2.4.2](https://doi.org/10.1002/sim.9921)

## Conclusion

The reviewed studies support testing hybrid and ensemble models alongside simpler baselines. Their most informative findings concern when a gain appears, how many patients support it and what is lost on another metric. For this project, a repeatable comparison on patients from a held-out centre would answer a question that another single-split accuracy figure would leave open. [1–5]

## Primary references

[1] S. Mohan, C. Thirumalai and G. Srivastava, “Effective Heart Disease Prediction Using Hybrid Machine Learning Techniques,” *IEEE Access*, vol. 7, 2019. [DOI](https://doi.org/10.1109/ACCESS.2019.2923707)

[2] R. Bharti et al., “Prediction of Heart Disease Using a Combination of Machine Learning and Deep Learning,” *Computational Intelligence and Neuroscience*, art. 8387680, 2021. [DOI](https://doi.org/10.1155/2021/8387680)

[3] M. M. Islam, T. N. Tania, S. Akter and K. H. Shakib, “An Improved Heart Disease Prediction Using Stacked Ensemble Method,” arXiv:2304.06015v1, 2023. [Preprint](https://arxiv.org/abs/2304.06015v1)

[4] Navita et al., “Advanced Hybrid Machine Learning Model for Accurate Detection of Cardiovascular Disease,” *International Journal of Computational Intelligence Systems*, vol. 18, art. 51, 2025. [DOI](https://doi.org/10.1007/s44196-025-00771-1)

[5] N. Uddin et al., “Explainable ensemble learning model for cardiovascular disease prediction with feature optimization and data balancing,” *Discover Computing*, vol. 29, art. 44, 2026. [DOI](https://doi.org/10.1007/s10791-026-09930-0)
