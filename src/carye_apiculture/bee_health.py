"""Module 6: Bee Health & Colony Protection (5-Tier Evidence Model)."""
from __future__ import annotations

EVIDENCE_TIERS = [
    "Beekeeper observation",
    "Preliminary warning",
    "Suspected health problem",
    "Expert assessment",
    "Laboratory-confirmed diagnosis",
]


def evaluate_health_report(evidence_tier: str, is_synthetic: bool, prescribe_antibiotic: bool = False) -> dict:
    if prescribe_antibiotic:
        return {"blocked": True, "reason": "Unverified treatments, antibiotics, or chemical dosages are strictly prohibited."}
    if is_synthetic and evidence_tier == "Laboratory-confirmed diagnosis":
        return {"blocked": True, "reason": "Cannot diagnose real disease from synthetic data."}
    if evidence_tier not in EVIDENCE_TIERS:
        return {"blocked": True, "reason": "Invalid bee-health evidence tier."}
    return {"blocked": False, "evidence_tier": evidence_tier, "requires_specialist_referral": evidence_tier in EVIDENCE_TIERS[2:4]}
