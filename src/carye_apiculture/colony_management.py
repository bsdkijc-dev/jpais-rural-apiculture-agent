"""Module 5: Colony Establishment & Responsible Management."""
from __future__ import annotations


def validate_colony_sourcing(origin: str, wild_nest_destroyed: bool, trained_personnel: bool) -> dict:
    if wild_nest_destroyed or origin == "destructive_wild_harvest":
        return {"approved": False, "reason": "Destructive wild-nest collection is strictly prohibited."}
    if not trained_personnel:
        return {"approved": False, "reason": "Trained and authorised personnel required for colony transfers."}
    return {"approved": True, "origin": origin}
