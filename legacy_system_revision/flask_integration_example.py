"""Example integration point for the existing Flask /predict route.

Adapt the model loading, feature extraction, database calls and template
response to the actual application. Google Cloud authentication is provided
by Application Default Credentials (ADC).
"""
from flask import jsonify

from legacy_system_revision.web_risk import check_with_web_risk, normalize_http_url


def prediction_response(normalized_url: str, model_prediction: int):
    """Build a conservative JSON response after the ML model has predicted.

    model_prediction: 1 means legitimate and 0 means phishing in the original
    undergraduate application's described convention. Verify this mapping
    against the model before integrating.
    """
    threat_check = check_with_web_risk(normalized_url)

    if threat_check["status"] == "known_threat":
        overall_status = "warning_known_threat"
        message = "Warning: this URL appears on a known threat list. Do not proceed."
    elif model_prediction == 0:
        overall_status = "warning_model_phishing"
        message = "The machine-learning model classified this URL as potentially phishing."
    elif threat_check["status"] == "no_known_match":
        overall_status = "no_known_threat_match_model_legitimate"
        message = (
            "The model classified this URL as legitimate and Web Risk returned no known-threat match. "
            "Neither result guarantees that the URL is safe."
        )
    else:
        overall_status = "external_check_unavailable"
        message = (
            "The model result is available, but the external threat-intelligence check is unavailable. "
            "Do not treat this as an independently verified safe result."
        )

    return jsonify({
        "model_prediction": "legitimate" if model_prediction == 1 else "potentially_phishing",
        "web_risk": threat_check,
        "overall_status": overall_status,
        "message": message,
    })


# Inside the existing route, after URL normalisation and ML prediction:
# return prediction_response(nurl, int(prediction[0]))
