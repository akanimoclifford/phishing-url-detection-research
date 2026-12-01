# Research Protocol

## 1. Working title

**Reassessing K-Nearest Neighbours, Random Forest, and Ensemble Learning for Phishing URL Detection: A Reproducible Evaluation**

Provisional; refine after the literature review establishes the actual gap.

## 2. Background and relationship to undergraduate project

The undergraduate project proposed a phishing-detection system combining KNN, Random Forest, an ensemble decision and social-media engagement information. Its report describes URL/domain features and a web application. This new study is separate, using a public benchmark; it does not claim to reproduce the unavailable original dataset, source code or social-media API experiment.

The undergraduate report contains an inconsistency between its stated 80:20 split and the 70:30 split in its code appendix. The new study records its split protocol explicitly.

## 3. Research problem

Published phishing-detection performance is difficult to compare when datasets, feature representations, split strategies, label conventions and metrics differ. A reproducible comparison should report class-specific metrics, transparent preprocessing and sensitivity to potentially score-like or probability-derived features.

## 4. Research questions

- RQ1: How do KNN and Random Forest compare with Logistic Regression and Histogram-based Gradient Boosting on PhiUSIIL?
- RQ2: Does a soft-voting ensemble of Random Forest and Histogram-based Gradient Boosting improve phishing-class performance over its component models?
- RQ3: How sensitive are results to excluding numeric variables whose names indicate probability, similarity, score, rank, reputation or confidence?
- RQ4: What trade-offs arise between phishing recall, precision, PR-AUC, balanced accuracy and computational cost?

## 5. Dataset and provenance

Primary source: UCI Machine Learning Repository, PhiUSIIL Phishing URL (Website), dataset ID 967.

Citation: Prasad, A., & Chandra, S. (2024). *PhiUSIIL Phishing URL (Website)* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.1016/j.cose.2023.103545

UCI reports 235,795 observations: 134,850 legitimate and 100,945 phishing. Label 1 means legitimate; label 0 means phishing. Licence: CC BY 4.0. Record exact version, retrieval date, checksum and metadata before publication.

## 6. Target and features

Recode target to phishing=1 and legitimate=0. Primary experiment uses numeric predictors. Raw URL, domain, TLD, title, filename and other non-numeric text/identifier fields are excluded; URL is used for duplicate removal where available.

A sensitivity analysis removes numeric features with names containing prob, similarity, score, rank, reputation or confidence. This is a screening heuristic, not proof that remaining features are leakage-free. Inspect every feature's definition and dataset construction.

## 7. Data preparation

1. Retrieve dataset ID 967 from UCI.
2. Confirm target column and labels.
3. Recode labels explicitly.
4. Remove duplicate URLs where available.
5. Retain numeric predictors for this benchmark.
6. Convert infinite values to missing.
7. Remove all-empty and constant features.
8. Split with stratification and fixed seed.
9. Fit imputers/scalers inside training pipelines only.
10. Record counts, classes, selected features, software versions and configuration.

Log and justify deviations before examining final test metrics.

## 8. Models

- Logistic Regression: class-weighted linear baseline.
- KNN: distance-weighted, seven neighbours, standardised inputs.
- Random Forest: 250 trees, square-root feature sampling, minimum leaf size 2, balanced subsampling.
- Histogram Gradient Boosting: 150 iterations, learning rate 0.08, maximum 31 leaves.
- Soft voting: equal-weight probability average of Random Forest and Histogram Gradient Boosting.

These are fixed initial configurations, not optimised results. Any tuning must occur only within training data with leakage-safe validation.

## 9. Evaluation

Use a stratified random holdout and a separate exact-Domain-held-out split where possible. The latter is not temporal validation and may not equal registrable-domain isolation. Report accuracy, balanced accuracy, phishing precision/recall/F1, ROC-AUC, average precision, TN/FP/FN/TP and fit time. Add uncertainty estimates and paired comparisons where appropriate.

## 10. Reproducibility

- Random seed 42.
- Versioned dependencies and UCI dataset ID retrieval.
- Machine-readable metrics, predictions and run manifest.
- Git source and instructions.
- Versioned release archived through Zenodo after approval.

Prefer full data (`--sample-size 0`) for publication. Default 30,000-row pilot is only for pipeline checks. If full-data KNN is infeasible, justify a pre-specified sampling or approximate-neighbour method. Do not silently compare different training sample sizes.

## 11. Limitations

Single benchmark may not represent current campaigns; random splitting does not test future-time generalisation; features may encode collection artefacts; heuristic ablation cannot replace feature provenance review; original social-media signals are not included; benchmark performance does not prove deployment safety.

## 12. Ethics, licensing and authorship

Use public labelled benchmark data; verify licence and attribution. Do not scrape live sites or social-media accounts without permission and lawful basis. Author list must reflect intellectual contributions under the target journal policy. Do not omit contributors to conceal their role.

## 13. Publication gate

Run and independently verify full experiments; inspect leakage; complete literature review and novelty assessment; complete uncertainty analysis; seek qualified cybersecurity/ML review; verify venue scope, fees, indexing and policies; obtain author's approval of exact manuscript and release.
