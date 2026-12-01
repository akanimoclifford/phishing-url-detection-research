# Reassessing K-Nearest Neighbours, Random Forest, and Ensemble Learning for Phishing URL Detection: A Reproducible Evaluation

**Author:** Akanimo Clifford [confirm preferred academic author name and affiliation]  
**Affiliation:** [Insert institution/independent researcher affiliation as appropriate]  
**Corresponding author:** [Insert contact details only when preparing submission]

> **Draft status:** Structured manuscript draft only. Not ready for journal submission. Bracketed fields require evidence or author confirmation. No numerical results are included because the experiment has not yet been executed in an internet-enabled research environment.

## Abstract

Phishing websites remain a persistent cybersecurity threat, and machine-learning classifiers are widely investigated as a means of identifying malicious URLs. This study proposes a reproducible comparative evaluation of K-Nearest Neighbours (KNN), Random Forest, Logistic Regression, Histogram-based Gradient Boosting, and a soft-voting ensemble for phishing URL classification. The experiments use the PhiUSIIL Phishing URL (Website) dataset from the UCI Machine Learning Repository. The target labels are recoded so that phishing is the positive class. The protocol uses leakage-aware preprocessing pipelines, a stratified hold-out evaluation, class-specific metrics, an exact-domain-held-out evaluation, bootstrap confidence intervals, and a sensitivity analysis that excludes selected probability- and score-like features. The study will report phishing precision, recall, F1-score, balanced accuracy, ROC-AUC, average precision, confusion matrices, and computational cost. **Results and conclusions will be completed only after the code has been run and independently checked.**

**Keywords:** phishing detection; URL classification; machine learning; K-nearest neighbours; random forest; ensemble learning; reproducible research; cybersecurity.

## 1. Introduction

Phishing uses deceptive digital communications and websites to persuade individuals to disclose credentials, financial information, or other sensitive data. URL- and webpage-based machine-learning systems attempt to identify suspicious characteristics and classify a submitted URL as malicious or legitimate.

The author's undergraduate project explored a system combining KNN, Random Forest, an ensemble decision, and social-media engagement information. The present work extends that research interest through a separate, reproducible benchmark study. It does not reuse or claim access to the original training dataset or source code.

A key challenge in phishing-detection research is that performance can be affected by the dataset, label convention, feature construction, data splitting, class distribution, and evaluation metric. A high accuracy score alone may conceal a poor phishing recall or a high false-positive rate. Consequently, this study emphasises class-specific evaluation and transparent experimental design.

### 1.1 Aim

To conduct a reproducible comparative evaluation of selected machine-learning classifiers for phishing URL detection using a public benchmark dataset.

### 1.2 Objectives

1. Prepare and document the PhiUSIIL dataset using an explicit phishing-positive label convention.
2. Evaluate KNN, Random Forest, Logistic Regression, and Histogram-based Gradient Boosting under a consistent split and preprocessing protocol.
3. Evaluate a soft-voting ensemble of Random Forest and Histogram-based Gradient Boosting.
4. Conduct a feature-name-based sensitivity analysis and discuss its limitations.
5. Report class-specific performance, confusion matrices, and computational cost.

### 1.3 Research questions

[Insert the final research questions from the approved protocol.]

## 2. Related work

Complete this section through a systematic, current literature search before submission. Critically compare prior work in URL-based phishing detection; webpage-content and HTML-derived features; KNN and distance-based classification; Random Forest and tree ensembles; boosting and voting ensembles; dataset shift, temporal evaluation and unseen-domain generalisation; and feature leakage and reproducibility in cybersecurity datasets.

Do not cite papers unless bibliographic details and claims have been checked against the original publication. Discuss the dataset's associated paper as the source of the benchmark, not as independent evidence for the new experiment.

## 3. Materials and methods

### 3.1 Dataset

The study uses PhiUSIIL Phishing URL (Website), dataset ID 967, from the UCI Machine Learning Repository. The repository reports 235,795 observations, comprising 134,850 legitimate and 100,945 phishing URLs. Its documented label convention is 1 for legitimate and 0 for phishing. The dataset is licensed under CC BY 4.0.

**Dataset citation:** Prasad, A., & Chandra, S. (2024). *PhiUSIIL Phishing URL (Website)* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.1016/j.cose.2023.103545

Insert exact retrieval date, dataset checksum and post-cleaning row counts after the final run.

### 3.2 Target transformation and feature selection

Transform the target so phishing is coded as 1 and legitimate as 0. The primary experiment retains numeric predictors and excludes raw identifier/text fields. Remove duplicate URLs where the URL column is available.

A secondary feature set excludes numeric features whose names suggest probability, similarity, score, rank, reputation or confidence information. This is a sensitivity analysis only; feature-level inspection is required before claiming leakage has been controlled.

### 3.3 Experimental design

Use a stratified train/test split with a fixed random seed. Fit imputation and scaling within the training pipeline to avoid test-set information influencing preprocessing. Reserve the test set for final evaluation. A second evaluation groups observations by the dataset's Domain field so exact domains in the test partition are not present in training.

**Final split:** [Insert actual counts and ratio from run_manifest.json.]  
**Random seed:** 42.  
**Software environment:** [Insert versions from run_manifest.json.]

### 3.4 Classifiers

Describe exact released-code parameter settings for Logistic Regression, KNN, Random Forest, Histogram-based Gradient Boosting and the soft-voting Random Forest/Histogram Gradient Boosting ensemble. Document and justify any parameter changes.

### 3.5 Evaluation metrics

Phishing is the positive class. Report accuracy, balanced accuracy, phishing precision, phishing recall, phishing F1-score, ROC-AUC, average precision, confusion matrix counts and model fitting time. Bootstrap percentile 95% confidence intervals are calculated for selected phishing-class metrics. Add appropriate paired statistical comparisons before journal submission.

## 4. Results

**Do not fill this section until the experiment has completed successfully.**

### 4.1 Dataset profile

[Insert actual row count, class distribution, feature count, exclusions, duplicates removed and checksum.]

### 4.2 Main model comparison

[Insert tables separately for random_stratified and unseen_domain_holdout from results/metrics.csv. Report confidence intervals and explain the performance gap between split strategies.]

### 4.3 Feature sensitivity analysis

[Compare the all-numeric feature set with the score/probability ablation. Do not infer that the heuristic removes all leakage.]

### 4.4 Error analysis

[Inspect false negatives and false positives. Discuss security implications and representative feature patterns without exposing live malicious URLs unnecessarily.]

## 5. Discussion

[Interpret actual findings in relation to the research questions and verified literature. Discuss whether the ensemble adds value, whether performance is robust to feature ablation, and whether model complexity is justified. Avoid claims of superiority based only on accuracy.]

## 6. Limitations

The study uses a single benchmark dataset and a random hold-out split. Such a design does not establish future-time performance or generalisation to unseen domains. The dataset contains precomputed URL- and webpage-derived variables, and feature provenance must be considered when interpreting results. The social-media signals discussed in the undergraduate project are not evaluated in this study. A separate temporal or external-dataset evaluation would be required before making deployment claims.

## 7. Conclusion

[Write only after results and discussion are complete. State what was measured, what the evidence supports and what remains uncertain.]

## Data and code availability

The source code will be released in a versioned public repository after final review. The dataset is available from UCI under its stated CC BY 4.0 licence. Archive the final code release with a DOI through Zenodo. Insert verified repository and DOI links only after publication.

## Author contributions

[Complete truthfully according to the target journal's authorship taxonomy/policy. Do not add or omit contributors inaccurately.]

## Funding

[State funding accurately. If none, use the journal's required no-funding statement.]

## Competing interests

[Declare any competing interests accurately.]

## References

Prasad, A., & Chandra, S. (2024). PhiUSIIL: A diverse security profile empowered phishing URL detection framework based on similarity index and incremental learning. *Computers & Security, 136*, 103545. https://doi.org/10.1016/j.cose.2023.103545

[Add verified primary research references after the literature review.]
