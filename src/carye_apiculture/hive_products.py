"""Module 10: Beeswax, Propolis & Village Value-Retention Enterprises."""
from __future__ import annotations


def validate_hive_product(product_type: str, therapeutic_claim: bool, village_margin_pct: float) -> dict:
    if therapeutic_claim:
        return {"approved": False, "reason": "Unsafe cosmetic, medicinal, or therapeutic claims are prohibited."}
    return {"approved": True, "product_type": product_type, "village_margin_pct": village_margin_pct}
