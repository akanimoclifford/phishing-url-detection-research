"""Server-side Google Cloud Web Risk lookup using Application Default Credentials.

No API key or downloaded service-account key is stored in this source tree.
Configure ADC locally or attach a service identity to the deployed runtime.
"""
from __future__ import annotations

import re
from urllib.parse import urlsplit


def normalize_http_url(raw_url: str) -> str:
    """Normalise a bare hostname to HTTPS and validate the result."""
    value = (raw_url or "").strip()
    if not value or len(value) > 4096:
        raise ValueError("Provide a valid URL no longer than 4096 characters.")
    if "://" not in value:
        if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", value):
            raise ValueError("Only HTTP or HTTPS URLs can be checked.")
        value = "https://" + value
    parts = urlsplit(value)
    if parts.scheme.lower() not in {"http", "https"} or not parts.hostname:
        raise ValueError("Only complete HTTP or HTTPS URLs can be checked.")
    if parts.username or parts.password:
        raise ValueError("URLs containing embedded credentials are not accepted.")
    return value


def _create_client_and_types():
    # Imported lazily so the rest of the application and unit tests can load
    # without initialising Google credentials until a lookup is requested.
    from google.cloud import webrisk_v1
    return webrisk_v1.WebRiskServiceClient(), webrisk_v1.ThreatType


def check_with_web_risk(url: str, timeout_seconds: float = 6.0) -> dict:
    """Return known_threat, no_known_match, invalid_url, or unavailable.

    The Google Cloud client library authenticates using Application Default
    Credentials. The submitted URL is sent to Google for the lookup; disclose
    this in the app privacy notice and avoid logging submitted URLs.
    """
    try:
        checked_url = normalize_http_url(url)
    except ValueError as exc:
        return {"status": "invalid_url", "threat_types": [], "message": str(exc)}

    try:
        client, threat_type = _create_client_and_types()
        response = client.search_uris(
            uri=checked_url,
            threat_types=[
                threat_type.SOCIAL_ENGINEERING,
                threat_type.MALWARE,
            ],
            timeout=timeout_seconds,
        )
        raw_types = getattr(getattr(response, "threat", None), "threat_types", []) or []
        names_by_value = {
            int(threat_type.SOCIAL_ENGINEERING): "SOCIAL_ENGINEERING",
            int(threat_type.MALWARE): "MALWARE",
        }
        matches = sorted({names_by_value[int(item)] for item in raw_types if int(item) in names_by_value})
    except Exception:
        # Do not include exception text: SDK errors can contain request metadata.
        return {
            "status": "unavailable",
            "threat_types": [],
            "message": "Threat-intelligence service is unavailable or credentials are not configured.",
        }

    if matches:
        return {
            "status": "known_threat",
            "threat_types": matches,
            "message": "The URL matches a known threat list entry.",
        }
    return {
        "status": "no_known_match",
        "threat_types": [],
        "message": "No match was returned by the current Web Risk threat lists; this does not guarantee safety.",
    }
