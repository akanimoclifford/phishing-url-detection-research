"""Reproducible phishing URL benchmark with random and domain-held-out tests."""
from __future__ import annotations

import argparse
import json
import platform
import re
import sys
import time
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.base import clone
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier, VotingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, average_precision_score, balanced_accuracy_score,
    confusion_matrix, f1_score, precision_score, recall_score, roc_auc_score,
)
from sklearn.model_selection import GroupShuffleSplit, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

RANDOM_STATE = 42
LEAKAGE_NAME_PATTERN = re.compile(
    r"(prob|similarity|score|rank|reputation|confidence|legitimateprob)",
    flags=re.IGNORECASE,
)


def recode_phishing_target(target: pd.Series) -> pd.Series:
    """Return phishing=1 and legitimate=0 (UCI PhiUSIIL uses 0=phishing, 1=legitimate)."""
    raw = pd.Series(target).reset_index(drop=True)
    values = set(raw.dropna().unique().tolist())
    if values.issubset({0, 1, 0.0, 1.0}):
        return (raw.astype(int) == 0).astype(int)

    normalized = raw.astype(str).str.strip().str.lower()
    mapping = {}
    for value in normalized.unique():
        if "phish" in value or value in {"malicious", "bad", "unsafe"}:
            mapping[value] = 1
        elif "legit" in value or value in {"benign", "good", "safe"}:
            mapping[value] = 0
    mapped = normalized.map(mapping)
    if mapped.isna().any() or mapped.nunique() != 2:
        raise ValueError(f"Cannot safely map target labels: {sorted(values, key=str)}")
    return mapped.astype(int)


def fetch_dataset():
    try:
        from ucimlrepo import fetch_ucirepo
    except ImportError as exc:
        raise RuntimeError("Install requirements.txt before running.") from exc

    dataset = fetch_ucirepo(id=967)
    X = dataset.data.features.copy().reset_index(drop=True)
    y_frame = dataset.data.targets.copy().reset_index(drop=True)
    if y_frame.shape[1] != 1:
        raise ValueError(f"Expected one target column; got {list(y_frame.columns)}")
    y = recode_phishing_target(y_frame.iloc[:, 0])
    metadata = {
        "dataset_id": 967,
        "dataset_name": "PhiUSIIL Phishing URL (Website)",
        "uci_url": "https://archive.ics.uci.edu/dataset/967/phiusil+phishing+url+dataset",
        "target_original_column": str(y_frame.columns[0]),
        "original_target_values": sorted(
            [str(v) for v in y_frame.iloc[:, 0].dropna().unique()]
        ),
    }
    return X, y, metadata


def prepare_features(X: pd.DataFrame, y: pd.Series):
    """Deduplicate URLs, retain numeric predictors, and preserve domain groups."""
    X = X.copy().reset_index(drop=True)
    y = y.copy().reset_index(drop=True)

    domain_col = next(
        (c for c in X.columns if str(c).strip().lower() == "domain"), None
    )
    groups = X[domain_col].fillna("__MISSING_DOMAIN__").astype(str) if domain_col else None

    url_col = next((c for c in X.columns if str(c).strip().lower() == "url"), None)
    if url_col is not None:
        url_values = X[url_col].astype(str)
        duplicate_mask = url_values.duplicated(keep=False)
        if duplicate_mask.any():
            conflict = pd.DataFrame({
                "url": url_values[duplicate_mask],
                "label": y[duplicate_mask].astype(int),
            }).groupby("url")["label"].nunique().gt(1)
            if conflict.any():
                raise ValueError(
                    f"{int(conflict.sum())} duplicate URL(s) have conflicting labels; "
                    "resolve and document them rather than silently keeping one label."
                )
        keep = ~url_values.duplicated(keep="first")
        X = X.loc[keep].reset_index(drop=True)
        y = y.loc[keep].reset_index(drop=True)
        if groups is not None:
            groups = groups.loc[keep].reset_index(drop=True)

    excluded_names = {"filename", "id", "index", "url", "domain", "tld", "title"}
    numeric_cols = [
        c for c in X.columns
        if pd.api.types.is_numeric_dtype(X[c])
        and str(c).strip().lower() not in excluded_names
    ]
    if not numeric_cols:
        raise ValueError("No numeric predictor columns remain.")

    X_num = X[numeric_cols].replace([np.inf, -np.inf], np.nan)
    X_num = X_num.dropna(axis=1, how="all")
    nonconstant = [c for c in X_num.columns if X_num[c].nunique(dropna=True) > 1]
    X_num = X_num[nonconstant]
    if X_num.shape[1] == 0:
        raise ValueError("No usable numeric predictors remain.")
    return X_num.reset_index(drop=True), y.reset_index(drop=True), groups, [str(c) for c in X_num.columns]


def make_models():
    logistic = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(
            max_iter=1500, class_weight="balanced", random_state=RANDOM_STATE
        )),
    ])
    knn = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("model", KNeighborsClassifier(
            n_neighbors=7, weights="distance", algorithm="brute", n_jobs=-1
        )),
    ])
    rf = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("model", RandomForestClassifier(
            n_estimators=250, max_features="sqrt", min_samples_leaf=2,
            class_weight="balanced_subsample", n_jobs=-1, random_state=RANDOM_STATE,
        )),
    ])
    hgb = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("model", HistGradientBoostingClassifier(
            max_iter=150, learning_rate=0.08, max_leaf_nodes=31,
            l2_regularization=1.0, random_state=RANDOM_STATE,
        )),
    ])
    ensemble = VotingClassifier(
        estimators=[("rf", clone(rf)), ("hgb", clone(hgb))],
        voting="soft", weights=[1, 1],
    )
    return {
        "LogisticRegression": logistic,
        "KNN": knn,
        "RandomForest": rf,
        "HistGradientBoosting": hgb,
        "SoftVoting_RF_HGB": ensemble,
    }


def bootstrap_intervals(y_true, y_prob, n_bootstrap=500, seed=RANDOM_STATE):
    """Percentile 95% bootstrap CIs for phishing precision, recall, F1 and AP."""
    y_true = np.asarray(y_true, dtype=int)
    y_prob = np.asarray(y_prob, dtype=float)
    rng = np.random.default_rng(seed)
    estimates = {"precision_phishing": [], "recall_phishing": [], "f1_phishing": [], "pr_auc_average_precision": []}
    n = len(y_true)
    for _ in range(n_bootstrap):
        idx = rng.integers(0, n, size=n)
        yt = y_true[idx]
        yp = (y_prob[idx] >= 0.5).astype(int)
        if np.unique(yt).size < 2:
            continue
        estimates["precision_phishing"].append(precision_score(yt, yp, zero_division=0))
        estimates["recall_phishing"].append(recall_score(yt, yp, zero_division=0))
        estimates["f1_phishing"].append(f1_score(yt, yp, zero_division=0))
        estimates["pr_auc_average_precision"].append(average_precision_score(yt, y_prob[idx]))
    out = {}
    for metric, vals in estimates.items():
        if vals:
            lo, hi = np.percentile(vals, [2.5, 97.5])
            out[f"{metric}_ci95_low"] = float(lo)
            out[f"{metric}_ci95_high"] = float(hi)
        else:
            out[f"{metric}_ci95_low"] = None
            out[f"{metric}_ci95_high"] = None
    return out


def evaluate_model(name, feature_set, split_type, estimator, X_train, X_test, y_train, y_test, out_dir):
    started = time.time()
    estimator.fit(X_train, y_train)
    fit_seconds = time.time() - started
    y_pred = estimator.predict(X_test)
    y_prob = estimator.predict_proba(X_test)[:, 1]
    tn, fp, fn, tp = confusion_matrix(y_test, y_pred, labels=[0, 1]).ravel()

    row = {
        "split_type": split_type,
        "feature_set": feature_set,
        "model": name,
        "n_train": int(len(y_train)),
        "n_test": int(len(y_test)),
        "accuracy": float(accuracy_score(y_test, y_pred)),
        "balanced_accuracy": float(balanced_accuracy_score(y_test, y_pred)),
        "precision_phishing": float(precision_score(y_test, y_pred, zero_division=0)),
        "recall_phishing": float(recall_score(y_test, y_pred, zero_division=0)),
        "f1_phishing": float(f1_score(y_test, y_pred, zero_division=0)),
        "roc_auc": float(roc_auc_score(y_test, y_prob)),
        "pr_auc_average_precision": float(average_precision_score(y_test, y_prob)),
        "true_negative": int(tn), "false_positive": int(fp),
        "false_negative": int(fn), "true_positive": int(tp),
        "fit_seconds": round(fit_seconds, 3),
    }
    row.update(bootstrap_intervals(y_test, y_prob))

    safe = re.sub(r"[^A-Za-z0-9_-]+", "_", f"{split_type}_{feature_set}_{name}")
    pd.DataFrame({
        "y_true_phishing": np.asarray(y_test),
        "y_pred_phishing": np.asarray(y_pred),
        "probability_phishing": np.asarray(y_prob),
    }).to_csv(out_dir / f"predictions_{safe}.csv", index=False)
    joblib.dump(estimator, out_dir / "models" / f"{safe}.joblib")
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample-size", type=int, default=30000,
                        help="Pilot sample size; use 0 for all records.")
    parser.add_argument("--test-size", type=float, default=0.20)
    parser.add_argument("--output-dir", type=Path, default=Path("results"))
    args = parser.parse_args()
    if args.sample_size < 0:
        parser.error("--sample-size must be zero or positive.")
    if not 0.1 <= args.test_size <= 0.4:
        parser.error("--test-size must be between 0.10 and 0.40.")

    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    (out / "models").mkdir(exist_ok=True)

    print("Retrieving PhiUSIIL from UCI...")
    X_raw, y, metadata = fetch_dataset()
    X, y, groups, _ = prepare_features(X_raw, y)
    prepared_rows = len(X)
    group_count = int(groups.nunique()) if groups is not None else None

    if args.sample_size and args.sample_size < len(X):
        sample_idx, _ = train_test_split(
            np.arange(len(X)), train_size=args.sample_size,
            stratify=y, random_state=RANDOM_STATE
        )
        X = X.iloc[sample_idx].reset_index(drop=True)
        y = y.iloc[sample_idx].reset_index(drop=True)
        if groups is not None:
            groups = groups.iloc[sample_idx].reset_index(drop=True)

    feature_sets = {"all_numeric": list(X.columns)}
    conservative = [c for c in X.columns if not LEAKAGE_NAME_PATTERN.search(str(c))]
    if conservative and len(conservative) < len(X.columns):
        feature_sets["score_probability_ablation"] = conservative

    split_specs = []
    rand_idx = np.arange(len(X))
    tr, te = train_test_split(
        rand_idx, test_size=args.test_size, stratify=y, random_state=RANDOM_STATE
    )
    split_specs.append(("random_stratified", tr, te))

    domain_split_available = False
    domain_overlap_count = None
    if groups is not None and groups.nunique() > 1:
        splitter = GroupShuffleSplit(
            n_splits=1, test_size=args.test_size, random_state=RANDOM_STATE
        )
        gtr, gte = next(splitter.split(X, y, groups=groups))
        if y.iloc[gtr].nunique() == 2 and y.iloc[gte].nunique() == 2:
            split_specs.append(("unseen_domain_holdout", gtr, gte))
            domain_split_available = True
            domain_overlap_count = int(
                len(set(groups.iloc[gtr]).intersection(set(groups.iloc[gte])))
            )

    results = []
    for split_type, train_idx, test_idx in split_specs:
        y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]
        X_train_all, X_test_all = X.iloc[train_idx], X.iloc[test_idx]
        for feature_set, columns in feature_sets.items():
            print(f"\n{split_type} | {feature_set} | {len(columns)} features")
            for name, estimator in make_models().items():
                print(f"  Training {name}...")
                row = evaluate_model(
                    name, feature_set, split_type, clone(estimator),
                    X_train_all[columns], X_test_all[columns],
                    y_train, y_test, out,
                )
                results.append(row)
                print(
                    f"    phishing F1={row['f1_phishing']:.4f}; "
                    f"PR-AUC={row['pr_auc_average_precision']:.4f}"
                )

    pd.DataFrame(results).to_csv(out / "metrics.csv", index=False)
    manifest = {
        **metadata,
        "original_rows": int(len(X_raw)),
        "rows_after_url_deduplication_and_feature_filtering": int(prepared_rows),
        "rows_in_analysis_sample": int(len(X)),
        "sample_size_argument": int(args.sample_size),
        "phishing_count_in_analysis": int(y.sum()),
        "legitimate_count_in_analysis": int((y == 0).sum()),
        "n_domain_groups": group_count,
        "domain_holdout_run": domain_split_available,
        "domain_overlap_count_expected_zero": domain_overlap_count,
        "split_types": [s[0] for s in split_specs],
        "random_state": RANDOM_STATE,
        "test_size": args.test_size,
        "feature_sets": {k: [str(c) for c in v] for k, v in feature_sets.items()},
        "bootstrap_replicates": 500,
        "python_version": sys.version,
        "platform": platform.platform(),
        "pandas_version": pd.__version__,
        "numpy_version": np.__version__,
        "scikit_learn_version": sklearn.__version__,
        "note": (
            "The default 30,000-row pilot is for workflow verification. "
            "Use --sample-size 0 for a full-data run. A random split does not "
            "measure future-time generalisation. Domain grouping uses the dataset's "
            "Domain field and may not equal registrable-domain grouping."
        ),
    }
    (out / "run_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"\nCompleted. Results written to {out.resolve()}")
    print("Verify the manifest, feature definitions, split integrity and metrics before publication.")


if __name__ == "__main__":
    main()
