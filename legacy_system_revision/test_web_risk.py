from types import SimpleNamespace
from unittest.mock import Mock, patch

from legacy_system_revision.web_risk import check_with_web_risk, normalize_http_url


def test_known_threat():
    client = Mock()
    client.search_uris.return_value = SimpleNamespace(
        threat=SimpleNamespace(threat_types=[2])
    )
    enum = SimpleNamespace(SOCIAL_ENGINEERING=2, MALWARE=1)
    with patch("legacy_system_revision.web_risk._create_client_and_types", return_value=(client, enum)):
        result = check_with_web_risk("https://example.com")
    assert result["status"] == "known_threat"
    assert result["threat_types"] == ["SOCIAL_ENGINEERING"]


def test_no_known_match():
    client = Mock()
    client.search_uris.return_value = SimpleNamespace(
        threat=SimpleNamespace(threat_types=[])
    )
    enum = SimpleNamespace(SOCIAL_ENGINEERING=2, MALWARE=1)
    with patch("legacy_system_revision.web_risk._create_client_and_types", return_value=(client, enum)):
        result = check_with_web_risk("https://example.com")
    assert result["status"] == "no_known_match"


def test_credentials_or_service_error_returns_unavailable():
    with patch("legacy_system_revision.web_risk._create_client_and_types", side_effect=RuntimeError("private auth detail")):
        result = check_with_web_risk("https://example.com")
    assert result["status"] == "unavailable"
    assert "private auth detail" not in str(result)


def test_normalize_http_url():
    assert normalize_http_url("example.com") == "https://example.com"


def test_rejects_non_http_scheme():
    try:
        normalize_http_url("javascript:alert(1)")
    except ValueError:
        return
    raise AssertionError("Non-HTTP URL should be rejected")
