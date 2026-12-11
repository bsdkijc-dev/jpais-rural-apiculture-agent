"""Module 8: Honey Harvesting & Production Management."""
from __future__ import annotations


def check_harvest_readiness(reserve_retained_pct: float, brood_damaged: bool) -> dict:
    if brood_damaged or reserve_retained_pct < 20.0:
        return {"approved": False, "reason": "Harvesting must retain >=20% colony survival reserves and avoid brood damage."}
    return {"approved": True, "reserve_retained_pct": reserve_retained_pct}
