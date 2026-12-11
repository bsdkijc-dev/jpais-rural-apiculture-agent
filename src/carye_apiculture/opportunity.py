"""Module 2: Local Apiculture Opportunity & Equity Intelligence."""
from __future__ import annotations

SUITABILITY_TIERS = (
    "suitable_habitat",
    "potentially_suitable_habitat",
    "verified_apiary_suitability",
    "commercially_viable_location",
)


def classify_opportunity(floral_score: float, youth_underemployment_pct: float, pesticide_buffer_m: int, verified_field: bool) -> str:
    if pesticide_buffer_m < 100 or floral_score < 40:
        return "potentially_suitable_habitat"
    if not verified_field:
        return "suitable_habitat"
    if youth_underemployment_pct >= 20 and floral_score >= 70:
        return "commercially_viable_location"
    return "verified_apiary_suitability"
