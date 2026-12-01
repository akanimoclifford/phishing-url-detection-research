# Reproducible Phishing URL Detection Study

**Working title:** Reassessing K-Nearest Neighbours, Random Forest, and Ensemble Learning for Phishing URL Detection: A Reproducible Evaluation

This repository is an initial research implementation and protocol building on the author's undergraduate phishing-detection system. It supports a transparent comparative study using the public PhiUSIIL Phishing URL (Website) dataset (UCI dataset ID 967).

## Status

**Work in progress.** No model performance results are claimed until a successful run artifact has been inspected and validated. A GitHub Actions workflow is configured to run unit tests and a 30,000-row pilot on relevant pushes. Check the Actions tab for its status. Do not treat this repository as a completed empirical paper or submit it as such.

## Research questions

1. How do KNN and Random Forest compare with Logistic Regression and Histogram-based Gradient Boosting?
2. Does a soft-voting ensemble of tree-based classifiers improve performance?
3. How sensitive are findings to excluding features whose names suggest probability, similarity, score, rank, reputation, or confidence information?
4. What are phishing-class precision, recall, F1, balanced accuracy, ROC-AUC and average precision?

## Dataset

PhiUSIIL Phishing URL (Website), UCI Machine Learning Repository, dataset ID 967:
- 235,795 records (134,850 legitimate; 100,945 phishing, as documented by UCI)
- UCI label: 1 = legitimate; 0 = phishing
- Licence: CC BY 4.0
- Citation: Prasad, A. & Chandra, S. (2024). PhiUSIIL Phishing URL (Website) [Dataset]. UCI Machine Learning Repository. https://doi.org/10.1016/j.cose.2023.103545

Raw data is not included. The script retrieves the dataset using ucimlrepo.

## Run in Google Colab

Open the prepared notebook in Colab: https://colab.research.google.com/github/akanimoclifford/phishing-url-detection-research/blob/main/notebooks/Phishing_URL_Detection_Reproducible_Run.ipynb

Sign in to Google, choose Runtime > Run all, and download the generated pilot-results ZIP at the end. The notebook retrieves UCI dataset 967 itself; no manual dataset upload is needed.

## Quick start

Python 3.10+: create a virtual environment, install requirements.txt, then run:

    python -m src.run_experiment --sample-size 30000

The 30,000-row pilot is for workflow testing, not automatically publication-ready. For all rows use --sample-size 0. KNN may be computationally expensive; record hardware, runtimes and any sampling decisions.

## Experimental design

- Recode target so phishing = 1 and legitimate = 0.
- Remove duplicate URLs; reject conflicting labels.
- Exclude raw identifiers and non-numeric text from the numeric-feature experiment.
- Use stratified random holdout and, where available, exact-domain-held-out split.
- Fit preprocessing within scikit-learn pipelines.
- Models: Logistic Regression, KNN, Random Forest, Histogram Gradient Boosting, and soft-voting RF + HGB.
- A feature-name screening ablation removes names suggesting probability, similarity, score, rank, reputation or confidence. This is only a heuristic, not proof of leakage removal.
- Bootstrap percentile 95% intervals for selected phishing metrics.

## Limitations and integrity

1. PhiUSIIL includes URL and webpage-source-derived features; feature provenance and potential leakage require a full audit.
2. Random splits do not establish future-campaign generalisation. Domain-held-out splits do not replace temporal or cross-dataset validation.
3. Benchmark performance does not establish deployment safety.
4. This study does not validate social-media reactions/comments from the undergraduate project.
5. Novelty must be established through a current literature review before submission.
6. Keep the undergraduate thesis distinct from this new study. Describe it as an archived undergraduate project unless peer-reviewed publication is independently verified.
7. Include all contributors who meet authorship criteria. Do not upload secrets, API tokens, private keys, personal data or the original thesis without permission and redaction.

See docs/ for protocol, feature audit, literature map, manuscript scaffold and integrity checklist.