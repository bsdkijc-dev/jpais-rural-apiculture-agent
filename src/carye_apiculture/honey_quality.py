"""Module 9: Democratised Honey Quality & Food Safety Intelligence (SNI 8664:2024)."""
from __future__ import annotations

SNI_8664_2024_LIMITS = {
    "madu_budidaya": {"max_moisture": 22.0, "min_diastase": 3.0, "max_hmf": 50.0},
    "madu_hutan": {"max_moisture": 22.0, "min_diastase": 3.0, "max_hmf": 50.0},
    "madu_lebah_tanpa_sengat": {"max_moisture": 27.5, "min_diastase": 1.0, "max_hmf": 40.0},
}


def validate_sni_8664_2024(
    category: str,
    moisture_pct: float,
    diastase_dn: float,
    hmf_mg_kg: float,
    chloramphenicol_detected: bool,
    verification_level: str,
) -> dict:
    if category not in SNI_8664_2024_LIMITS:
        return {"compliant": False, "reason": "Unknown SNI 8664:2024 category."}
    if chloramphenicol_detected:
        return {"compliant": False, "reason": "Chloramphenicol residue detected; food safety block."}
    if verification_level == "visual_inspection":
        return {"compliant": False, "reason": "Visual inspection cannot prove purity."}
    lim = SNI_8664_2024_LIMITS[category]
    ok = moisture_pct <= lim["max_moisture"] and diastase_dn >= lim["min_diastase"] and hmf_mg_kg <= lim["max_hmf"]
    return {"compliant": ok, "verification_level": verification_level, "standard": "SNI 8664:2024"}
