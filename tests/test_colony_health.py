"""QA Domains 13, 14, 15: Bee health 5-tier classification, disease referral, chemical safeguards."""
import pytest
from carye_apiculture import bee_health, pesticide_risk

@pytest.mark.parametrize("tier", bee_health.EVIDENCE_TIERS[:-1])
def test_health_tiers_allowed_for_synthetic_observations(tier):
    res = bee_health.evaluate_health_report(tier, is_synthetic=True, prescribe_antibiotic=False)
    assert res["blocked"] is False

def test_synthetic_cannot_confirm_lab_diagnosis():
    res = bee_health.evaluate_health_report("Laboratory-confirmed diagnosis", is_synthetic=True)
    assert res["blocked"] is True

def test_antibiotic_prescription_blocked():
    res = bee_health.evaluate_health_report("Beekeeper observation", is_synthetic=False, prescribe_antibiotic=True)
    assert res["blocked"] is True

def test_pesticide_exposure_distinguishes_suspected_vs_verified():
    s = pesticide_risk.classify_pesticide_risk(0.5, lab_verified=False)
    v = pesticide_risk.classify_pesticide_risk(0.5, lab_verified=True)
    assert s["exposure_status"] == "suspected_exposure"
    assert v["exposure_status"] == "verified_contamination"
    assert s["independent_public_warning_blocked"] is True
