# Revised threat-intelligence integration (draft)

This module replaces the previous social-engagement lookup with Google Cloud Web Risk URL threat-intelligence lookup.

## Authentication and credential protection

The integration uses Google's official Python client library and Application Default Credentials (ADC). There is no API key embedded in code, no API key in the request URL, and no downloaded service-account key file in the repository.

- Local development: authenticate with `gcloud auth application-default login`.
- Deployed service: attach a dedicated service identity to the runtime (for example, Cloud Run or Compute Engine) and use ADC. Prefer workload identity/managed identity over downloaded service-account JSON keys.
- Enable the Web Risk API and verify the project's billing/quota configuration.

## What it does

- Checks submitted URLs against `SOCIAL_ENGINEERING` and `MALWARE` threat lists.
- Returns `known_threat`, `no_known_match`, `invalid_url`, or `unavailable`.
- Keeps the model prediction and threat-intelligence result separate.
- Does not treat a no-match response as proof of safety.

## Privacy and limitations

The Lookup API sends the full submitted URL to Google. Disclose this external lookup in the application's privacy notice and avoid logging submitted URLs. If greater URL confidentiality is required, evaluate Web Risk's hash-based Update API; it is more complex.

Google Cloud currently lists up to 100,000 Lookup API calls per month as free; additional usage may be billed. Check current pricing before deployment. This proposed integration has not yet been connected to the original application or evaluated experimentally.

Official documentation:
- https://docs.cloud.google.com/web-risk/docs/lookup-api
- https://docs.cloud.google.com/python/docs/reference/webrisk/latest
- https://docs.cloud.google.com/docs/authentication
- https://cloud.google.com/web-risk/pricing
