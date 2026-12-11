"""Module 12: Pesticide Exposure & Environmental Justice Risk Intelligence."""
from __future__ import annotations


def classify_pesticide_risk(drift_score: float, lab_verified: bool) -> dict:
    status = "verified_contamination" if lab_verified else ("suspected_exposure" if drift_score >= 0.35 else "no_exposure_detected")
    return {
        "exposure_status": status,
        "agent65_referral_required": status != "no_exposure_detected",
        "independent_public_warning_blocked": True,
    }
