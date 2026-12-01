# Feature provenance and leakage audit

## Why this audit is mandatory

UCI documentation states that PhiUSIIL includes features extracted from URL strings and webpage source code. It explicitly identifies derived features including `CharContinuationRate`, `URLTitleMatchScore`, `URLCharProb`, and `TLDLegitimateProb`. The variables list also includes `URLSimilarityIndex`. These engineered or similarity/probability-oriented variables may encode information beyond raw URL lexical evidence. Their use is not automatically invalid, but their origin and dependence must be tested and described.

## Minimum audit before publication

1. Retrieve all variable descriptions through `dataset.variables` from UCI.
2. Export the complete variable dictionary to `results/variable_dictionary.csv`.
3. Categorise every predictor as raw URL lexical/structural; domain/TLD metadata; webpage/HTML-derived; engineered similarity/probability/score; identifier/non-predictive metadata; or unclear provenance.
4. Identify features whose computation uses the target, target-derived statistics, or resources unavailable at inference time.
5. Exclude identifiers and target-derived features from predictive experiments.
6. Report raw/structural and expanded feature sets separately if defensible groupings can be established.
7. Do not claim name-based ablation proves absence of leakage.

## Known derived-feature warning

The starter implementation's name-based filter is only a first-pass sensitivity check. It does not guarantee removal of all derived variables. In particular, `CharContinuationRate` is not caught by the filter despite UCI describing it as derived. Before publication, replace the heuristic with an explicit, reviewed feature list based on the full variable dictionary, and record included columns in the run manifest.

## Source

UCI Machine Learning Repository, PhiUSIIL Phishing URL (Website), dataset 967: https://archive.ics.uci.edu/dataset/967/phiusiil-phishing-url-dataset
