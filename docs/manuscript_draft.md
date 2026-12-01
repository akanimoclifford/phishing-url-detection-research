# Comparative Machine-Learning Evaluation for Phishing URL Detection Using the PhiUSIIL Benchmark: A Preliminary Reproducible Study

**Author:** Akanimo Clifford Ukpong  
**Affiliation:** Independent researcher; B.Sc. Computer Science, Akwa Ibom State University, Nigeria  
**Corresponding author:** akaniukpong@gmail.com  
**Manuscript status:** Preliminary empirical manuscript draft. Not yet suitable for journal submission.

## Abstract

Phishing URL detection remains an important cybersecurity problem, and machine-learning classifiers are frequently evaluated using public URL and webpage-feature datasets. This study reports a reproducible 30,000-row pilot comparison of Logistic Regression, K-Nearest Neighbours (KNN), Random Forest, Histogram Gradient Boosting (HGB), and a soft-voting Random Forest–HGB ensemble using the PhiUSIIL Phishing URL (Website) dataset (UCI dataset 967). The original UCI labels were recoded so that phishing was the positive class. After URL deduplication and numeric-feature filtering, 235,370 records remained available to the pipeline; a reproducible sample of 30,000 records was used for this pilot. Models were assessed using a stratified random holdout and a separate split that held out exact values of the dataset's Domain field. Across the ten random-split model/feature-set combinations, phishing F1 ranged from 0.9963 to 0.9998. Across the ten domain-held-out combinations, it ranged from 0.9927 to 1.0000. Several models achieved perfect observed scores on the domain-held-out test subset. The near-ceiling performance is encouraging as a benchmark result but requires cautious interpretation: this is a single-dataset pilot, feature provenance has not been fully audited, the domain grouping may not represent registrable-domain isolation, and no temporal or independent-dataset evaluation has been performed. The findings therefore establish successful execution of a reproducible comparison, not real-world effectiveness or deployment readiness.

**Keywords:** phishing URL detection; machine learning; K-nearest neighbours; random forest; gradient boosting; ensemble learning; PhiUSIIL; reproducibility; cybersecurity.

## 1. Introduction

Phishing websites and deceptive URLs are used to direct users toward fraudulent pages and credential-harvesting infrastructure. Automated classification can support detection by analysing URL characteristics and properties extracted from webpages. However, reported performance depends heavily on dataset construction, label definitions, feature provenance, data splitting and the choice of evaluation metrics.

This study extends the author's earlier undergraduate research in phishing detection. The 2023 BSc Computer Science project at Akwa Ibom State University explored KNN, Random Forest, ensemble classification, URL/domain features and social-media engagement indicators. The present work develops a separate reproducible benchmark experiment using a public dataset. It does not claim to reproduce the original project dataset or establish the effectiveness of its social-media component.

The objective is to compare several commonly used classifiers under a documented pipeline and to report phishing-specific performance rather than relying on accuracy alone.

### 1.1 Aim

To conduct a reproducible preliminary comparison of selected machine-learning classifiers for phishing URL detection using the PhiUSIIL benchmark.

### 1.2 Objectives

1. Retrieve and prepare the PhiUSIIL dataset with phishing explicitly coded as the positive class.
2. Compare Logistic Regression, KNN, Random Forest, Histogram Gradient Boosting and a soft-voting ensemble.
3. Evaluate models using a stratified random split and an exact-Domain-held-out split.
4. Report phishing-specific metrics, confusion matrices, confidence intervals and model fitting time.
5. Examine sensitivity to a name-based feature ablation and document its limitations.

### 1.3 Research questions

- RQ1: How do KNN and Random Forest compare with Logistic Regression and Histogram Gradient Boosting on the selected PhiUSIIL pilot sample?
- RQ2: Does soft voting of Random Forest and Histogram Gradient Boosting improve phishing-class performance over the component models?
- RQ3: How do results change when selected probability-, similarity- and score-named features are excluded?
- RQ4: What trade-offs are observed across phishing precision, recall, F1, balanced accuracy, average precision and fitting time?

## 2. Related work and research context

The PhiUSIIL dataset is associated with a framework that uses URL and webpage-derived information. Its documentation and original publication must be treated as the primary source for dataset construction and variable definitions. Prior work on phishing URL detection has also examined domain adaptation, dataset quality, malicious URL detection surveys, and the risks of evaluating models on duplicated or overlapping domains.

A full systematic literature review and claim-by-claim verification of cited studies remain outstanding. The current manuscript therefore does not claim that the algorithm comparison is novel or that it is the first evaluation of these methods on PhiUSIIL. Before submission, the related-work section must compare the present protocol directly with the original PhiUSIIL study and later work on generalisation, dataset quality, temporal evaluation and cross-dataset testing.

## 3. Materials and methods

### 3.1 Dataset

The experiment used PhiUSIIL Phishing URL (Website), UCI Machine Learning Repository dataset ID 967. UCI reports 235,795 records, with 134,850 legitimate and 100,945 phishing examples. The original target convention is 1 for legitimate and 0 for phishing. The target was recoded so that phishing = 1 and legitimate = 0. The dataset is distributed under CC BY 4.0.

**Dataset citation:** Prasad, A., & Chandra, S. (2024). *PhiUSIIL Phishing URL (Website)* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.1016/j.cose.2023.103545

### 3.2 Data preparation and sample

The run manifest records 235,795 original rows and 235,370 rows after URL deduplication and feature filtering. A 30,000-row analysis sample was selected using random state 42. The pilot sample contained 12,812 phishing and 17,188 legitimate records. The dataset was not exhaustively evaluated in this run.

The primary feature set included 50 numeric predictors. A secondary set retained 45 predictors after excluding variables whose names indicated probability, similarity or score-like information. This ablation is a sensitivity heuristic only. It does not establish that all remaining features are free of target leakage or dataset-construction artefacts.

### 3.3 Splitting strategy

Two evaluation strategies were used:

1. **Stratified random holdout:** 24,000 training observations and 6,000 test observations.
2. **Unseen-domain holdout:** 23,956 training observations and 6,044 test observations. The manifest records 220,086 Domain groups and zero expected exact-Domain overlap between training and test partitions.

The Domain-field split is not temporal validation and may not correspond to registrable-domain isolation. No future-time or independent external dataset evaluation was performed.

### 3.4 Models

Five classifiers were evaluated:
- Logistic Regression
- K-Nearest Neighbours
- Random Forest
- Histogram Gradient Boosting
- Soft Voting combining Random Forest and Histogram Gradient Boosting

The models were run using the committed experiment pipeline and its fixed initial configurations. The precise hyperparameters and preprocessing transformations should be copied from the versioned source code into the final submission version.

### 3.5 Metrics and uncertainty

The positive class was phishing. Metrics included accuracy, balanced accuracy, phishing precision, phishing recall, phishing F1, ROC-AUC, average precision, confusion matrix counts and fitting time. Percentile confidence intervals were estimated using 500 bootstrap replicates for selected metrics.

## 4. Results

### 4.1 Sample composition and split sizes

| Item | Value |
|---|---:|
| Original UCI records | 235,795 |
| Records after deduplication and feature filtering | 235,370 |
| Pilot sample | 30,000 |
| Phishing observations in pilot | 12,812 |
| Legitimate observations in pilot | 17,188 |
| Random training / test | 24,000 / 6,000 |
| Domain-held-out training / test | 23,956 / 6,044 |
| Bootstrap replicates | 500 |

### 4.2 Phishing F1 by model and split

| Model | Random, all numeric | Random, ablation | Domain-held-out, all numeric | Domain-held-out, ablation |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.9998 | 0.9994 | 1.0000 | 0.9986 |
| KNN | 0.9971 | 0.9963 | 0.9965 | 0.9927 |
| Random Forest | 0.9998 | 0.9998 | 1.0000 | 1.0000 |
| Histogram Gradient Boosting | 0.9998 | 0.9996 | 1.0000 | 0.9996 |
| Soft Voting (RF + HGB) | 0.9998 | 0.9996 | 1.0000 | 1.0000 |

### 4.3 Selected confusion matrices

The following are TN, FP, FN and TP counts for the phishing-positive class.

| Model / split | TN | FP | FN | TP |
|---|---:|---:|---:|---:|
| Logistic Regression, random, all numeric | 3,438 | 0 | 1 | 2,561 |
| KNN, random, all numeric | 3,434 | 4 | 11 | 2,551 |
| Random Forest, random, all numeric | 3,438 | 0 | 1 | 2,561 |
| Logistic Regression, domain-held-out, all numeric | 3,503 | 0 | 0 | 2,541 |
| KNN, domain-held-out, all numeric | 3,496 | 7 | 11 | 2,530 |
| Random Forest, domain-held-out, all numeric | 3,503 | 0 | 0 | 2,541 |

### 4.4 Interpretation

The observed pilot metrics were near ceiling across all five model families. KNN had the lowest phishing F1 in both split strategies, while Random Forest, Histogram Gradient Boosting, Logistic Regression and the soft-voting ensemble achieved near-perfect or perfect observed results in several conditions. Removing the selected score/probability/similarity-named variables produced only modest changes in the reported metrics.

These results should not be interpreted as proof that the models generalise to live phishing campaigns. The high scores may reflect the discriminative power of the remaining benchmark features, dataset-specific patterns, or feature/label construction effects. The present experiment does not resolve those possibilities.

## 5. Discussion

The pilot demonstrates that the version-controlled pipeline can retrieve the benchmark, construct two split strategies, fit five classifier configurations, produce predictions and calculate a consistent set of evaluation metrics. The results show that all evaluated models performed strongly on the selected sample, with KNN consistently below the other approaches.

The small differences between models do not justify claiming that one classifier is categorically superior. The soft-voting ensemble did not show a clear, consistent advantage over its strongest individual components. Similarly, the name-based feature ablation did not materially reduce performance, but this does not establish the absence of leakage.

The most important implication is methodological: near-perfect benchmark results need to be interpreted in the context of the dataset's feature-generation process and evaluation design. A stronger claim about phishing detection requires independent data, time-aware evaluation and a feature set that can be computed at the intended point of detection.

## 6. Limitations

1. The experiment is a 30,000-row pilot from one dataset, not a full-data evaluation.
2. The complete feature-provenance and leakage audit has not been completed.
3. The feature ablation is based on variable names and is not a substitute for feature-level provenance analysis.
4. The Domain grouping is based on the dataset's Domain field and may not represent registrable-domain grouping.
5. No temporal split or independent cross-dataset validation was performed.
6. The original undergraduate social-media engagement features were not evaluated.
7. Fitting times depend on the Colab runtime environment and should not be treated as hardware-independent benchmarks.
8. The current related-work review is preliminary and novelty has not been established.

## 7. Conclusion

A reproducible 30,000-row pilot comparing Logistic Regression, KNN, Random Forest, Histogram Gradient Boosting and a soft-voting ensemble was completed using the PhiUSIIL phishing URL benchmark. The models achieved high phishing-class F1 scores under both stratified random and exact-Domain-held-out evaluation. The results establish successful execution and provide preliminary comparative evidence within this dataset sample. They do not establish real-world detection effectiveness, future-campaign generalisation or deployment readiness. Any subsequent publication should retain these qualifications and should not overstate the significance of near-perfect benchmark scores.

## Data and code availability

The experiment code and Colab notebook are maintained at https://github.com/akanimoclifford/phishing-url-detection-research. The pilot results artifact was generated by the notebook and is available as a separate run ZIP. The raw dataset is retrieved from UCI and is not redistributed in this repository.

## Author contribution statement

The author developed the undergraduate project and the present research workflow. The final contribution statement must be updated if any additional researcher contributes substantially to study design, analysis, interpretation or manuscript preparation.

## Declarations

**Funding:** No external funding is reported for this pilot.  
**Conflicts of interest:** To be confirmed by the author before submission.  
**Ethics:** The study analyses a public, pre-labelled benchmark dataset and does not involve direct human-subject recruitment. Confirm any additional institutional requirements before submission.  
**Acknowledgements:** To be completed only where appropriate.

## References

Prasad, A., & Chandra, S. (2024). *PhiUSIIL Phishing URL (Website)* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.1016/j.cose.2023.103545

UCI Machine Learning Repository. (n.d.). *PhiUSIIL Phishing URL (Website), dataset 967*. https://archive.ics.uci.edu/dataset/967/phiusil-phishing-url-dataset

**Submission note:** This is a transparent preliminary manuscript draft, not a submission-ready journal article. Complete the literature review, verify source claims, document exact model hyperparameters from the code, and obtain qualified technical review before submission.
