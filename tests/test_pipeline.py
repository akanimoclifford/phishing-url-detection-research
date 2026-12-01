import pandas as pd
from src.run_experiment import recode_phishing_target, prepare_features


def test_recode_uci_labels():
    assert recode_phishing_target(pd.Series([1, 0, 1, 0])).tolist() == [0, 1, 0, 1]


def test_recode_text_labels():
    assert recode_phishing_target(pd.Series(["legitimate", "phishing"])).tolist() == [0, 1]


def test_prepare_features_deduplicates_and_keeps_domain_groups():
    X = pd.DataFrame({
        "URL": ["https://a.test", "https://a.test", "https://b.test"],
        "Domain": ["a.test", "a.test", "b.test"],
        "URLLength": [12, 12, 13],
        "IsHTTPS": [1, 1, 1],
        "FILENAME": ["a", "a", "b"],
    })
    X_out, y_out, groups, cols = prepare_features(X, pd.Series([0, 0, 1]))
    assert len(X_out) == len(y_out) == len(groups) == 2
    assert groups.tolist() == ["a.test", "b.test"]
    assert "URLLength" in cols
    assert "URL" not in cols and "Domain" not in cols


def test_conflicting_duplicate_url_labels_are_rejected():
    X = pd.DataFrame({
        "URL": ["https://a.test", "https://a.test"],
        "Domain": ["a.test", "a.test"],
        "URLLength": [12, 12],
    })
    try:
        prepare_features(X, pd.Series([0, 1]))
    except ValueError as exc:
        assert "conflicting labels" in str(exc)
    else:
        raise AssertionError("Conflicting duplicate URL labels should be rejected.")
