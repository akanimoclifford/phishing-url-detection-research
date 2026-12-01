from unittest.mock import Mock, patch
import requests
from legacy_system_revision.web_risk import check_with_web_risk, normalize_http_url


def test_missing_api_key_returns_unavailable(monkeypatch):
    monkeypatch.delenv("WEB_RISK_API_KEY", raising=False)
    result = check_with_web_risk("https://example.com")
    assert result["status"] == "unavailable"


def test_known_threat(monkeypatch):
    monkeypatch.setenv("WEB_RISK_API_KEY", "test-key")
    response = Mock()
    response.json.return_value = {"threat": {"threatTypes": ["SOCIAL_ENGINEERING"]}}
    with patch("legacy_system_revision.web_risk.requests.get", return_value=response):
        result = check_with_web_risk("https://example.com")
    assert result["status"] == "known_threat"
    assert result["threat_types"] == ["SOCIAL_ENGINEERING"]


def test_no_known_match(monkeypatch):
    monkeypatch.setenv("WEB_RISK_API_KEY", "test-key")
    response = Mock()
    response.json.return_value = {}
    with patch("legacy_system_revision.web_risk.requests.get", return_value=response):
        result = check_with_web_risk("https://example.com")
    assert result["status"] == "no_known_match"


def test_service_error_does_not_leak_key(monkeypatch):
    monkeypatch.setenv("WEB_RISK_API_KEY", "secret-test-key")
    with patch("legacy_system_revision.web_risk.requests.get", side_effect=requests.Timeout("secret-test-key")):
        result = check_with_web_risk("https://example.com")
    assert result["status"] == "unavailable"
    assert "secret-test-key" not in str(result)


def test_normalize_http_url():
    assert normalize_http_url("example.com") == "https://example.com"
