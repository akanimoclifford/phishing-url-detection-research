# Phishing URL Detection Research

**Research programme:** From an undergraduate phishing-detection prototype to reproducible machine-learning evaluation and robust phishing detection research.

**Working manuscript title:** *Comparative Machine-Learning Evaluation for Phishing URL Detection Using the PhiUSIIL Benchmark: A Preliminary Reproducible Study*

## Research lineage

This programme builds on the author's 2023 BSc Computer Science project at Akwa Ibom State University, which explored phishing detection using K-Nearest Neighbours (KNN), Random Forest, ensemble classification, URL/domain characteristics and social-media engagement indicators. The current benchmark study is a separate experiment; it does not claim to reproduce the original system or validate its social-media component.

The new research uses a version-controlled Python pipeline and Google Colab notebook to evaluate Logistic Regression, KNN, Random Forest, Histogram Gradient Boosting and a soft-voting ensemble on the public PhiUSIIL dataset.

## Current evidence status

**A 30,000-row pilot was executed successfully in Google Colab on 1 December 2026.** Its ZIP artifact, run manifest, metrics, predictions and fitted model files were inspected.

- UCI dataset ID: 967 (PhiUSIIL Phishing URL (Website))
- Original dataset size reported by UCI: 235,795 rows
- Rows after URL deduplication and numeric-feature filtering in this run: 235,370
- Pilot sample: 30,000 (12,812 phishing; 17,188 legitimate)
- Training/test: random split 24,000/6,000; domain-held-out split 23,956/6,044
- Models: Logistic Regression, KNN, Random Forest, Histogram Gradient Boosting, Soft Voting (RF + HGB)
- Evaluation: phishing precision, recall, F1, balanced accuracy, ROC-AUC, average precision, confusion matrices, fit time and 500-replicate bootstrap intervals

The pilot produced very high metrics: phishing F1 ranged from 0.9963 to 0.9998 on the random split and 0.9927 to 1.0000 on the domain-held-out split. Several models achieved 1.0000 on the domain-held-out test set. These are **benchmark pilot results**, not evidence of equivalent real-world or future-campaign performance.

## Important limitations

1. This is a 30,000-row sample from one public dataset, not a full-dataset or independent external validation.
2. The dataset includes URL- and webpage-derived features. The feature-provenance/leakage audit is incomplete.
3. The manifest's Domain grouping removes exact Domain overlap but may not equal registrable-domain isolation.
4. No temporal validation or cross-dataset test has been completed.
5. The score/probability ablation is a name-based heuristic, not proof that leakage is absent.
6. The original undergraduate social-media engagement component is not evaluated in this benchmark.
7. Google Web Risk integration in `legacy_system_revision/` is a proposed secure replacement pattern and has not been connected to a production system or empirically evaluated.

Do not describe the pilot as a validated production detector, a peer-reviewed publication, or proof of 99–100% real-world detection.

## Run in Google Colab

[Open the reproducible Colab notebook](https://colab.research.google.com/github/akanimoclifford/phishing-url-detection-research/blob/main/notebooks/Phishing_URL_Detection_Reproducible_Run.ipynb)

The notebook retrieves UCI dataset 967, runs tests and a 30,000-row pilot, and downloads the results ZIP.

## Quick start

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python -m src.run_experiment --sample-size 30000
```

Use `--sample-size 0` for the full dataset only after planning for compute time and preserving a reproducible run record.

## Repository contents

- `src/`: experiment pipeline
- `tests/`: pipeline tests
- `notebooks/`: Google Colab reproducible run
- `legacy_system_revision/`: proposed secure Google Web Risk integration example
- `docs/research_protocol.md`: protocol
- `docs/manuscript_draft.md`: manuscript with actual pilot results
- `docs/application/`: University of Lethbridge MSc application drafts

## Dataset citation

Prasad, A., & Chandra, S. (2024). *PhiUSIIL Phishing URL (Website)* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.1016/j.cose.2023.103545

## Research integrity

All figures must match the run artifact. Report the pilot sample size and limitations. Do not invent independent validation, novelty, journal acceptance or deployment results. Keep secrets, API tokens, private keys, personal data and the original thesis out of this public repository. Author lists must reflect genuine scholarly contributions.
