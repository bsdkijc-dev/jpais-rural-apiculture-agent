"""Module 7: Sustainable Forage & Commons Resource Management."""
from __future__ import annotations


def assess_forage_calendar(flora_species_count: int, invasive_planted: bool, monoculture_only: bool) -> dict:
    if invasive_planted or monoculture_only:
        return {"approved": False, "reason": "Monoculture or invasive plant introductions are prohibited."}
    return {"approved": flora_species_count >= 5, "flora_species_count": flora_species_count, "agent66_coordinated": True}
