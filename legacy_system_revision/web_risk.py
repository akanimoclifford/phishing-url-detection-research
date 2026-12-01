"""Server-side Google Cloud Web Risk lookup for URL threat intelligence.

The API key is read from WEB_RISK_API_KEY. Never hard-code it or expose it
in browser JavaScript, HTML, a public repository, or application responses.
"""
from __future__ import annotations

import os
from urllib.parse import urlsplit

import requests

WEB_RISK_ENDPOINT = "https://webrisk.googleapis.com/v1/uris:search"
THREAT_TYPES = ("SOCIAL_ENGINEERING", "MALWARE")


def _validate_http_url(url: str) -> str:
    value = (url or "").strip()
    if not value or len(value) > 4096:
        raise ValueError("Provide a valid URL no longer than 4096 characters.")
    parts = urlsplit(value)
    if parts.scheme.lower() not in {"http", "https"} or not parts.hostname:
        raise ValueError("Only complete HTTP or HTTPS URLs can be checked.")
    if parts.username or parts.password:
        raise ValueError("URLs containing embedded credentials are not accepted.")
    return value


def normalize_http_url(raw_url: str) -> str:
    """Normalise a bare hostname to HTTPS and validate the result."""
    value = (raw_url or "").strip()
    if not value:
        raise ValueError("A URL is required.")
    if "://" not in value:
        value = "https://" + value
    return _validate_http_url(value)


def check_with_web_risk(url: str, timeout_seconds: float = 6.0) -> dict:
    """Return known_threat, no_known_match, or unavailable.

    A no_known_match result is NOT proof that a URL is safe. The API receives
    the submitted URL, so disclose this external lookup in the app's privacy
    notice and avoid logging submitted URLs or request query strings.
    """
    try:
        checked_url = _validate_http_url(url)
    except ValueError as exc:
        return {"status": "invalid_url", "threat_types": [], "message": str(exc)}

    api_key = os.environ.get("WEB_RISK_API_KEY", "").strip()
    if not api_key:
        return {"status": "unavailable", "threat_types": [], "message": "External threat-intelligence check is not configured."}

    params = [("threatTypes", item) for item in THREAT_TYPES]
    params.extend([("uri", checked_url), ("key", api_key)])
    try:
        response = requests.get(WEB_RISK_ENDPOINT, params=params, timeout=timeout_seconds)
        response.raise_for_status()
        payload = response.json()
    except requests.Timeout:
        return {"status": "unavailable", "threat_types": [], "message": "Threat-intelligence lookup timed out."}
    except requests.RequestException:
        # Do not include exception text: it can contain the request URL and API key.
        return {"status": "unavailable", "threat_types": [], "message": "Threat-intelligence service could not be reached."}
    except ValueError:
        return {"status": "unavailable", "threat_types": [], "message": "Threat-intelligence service returned an invalid response."}

    threat = payload.get("threat") or {}
    matches = sorted(set(threat.get("threatTypes") or []))
    if matches:
        return {"status": "known_threat", "threat_types": matches, "expire_time": threat.get("expireTime"), "message": "The URL matches a known threat list entry."}
    return {"status": "no_known_match", "threat_types": [], "expire_time": None, "message": "No match was returned by the current Web Risk threat lists; this does not guarantee safety."}
