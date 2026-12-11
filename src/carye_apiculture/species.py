"""Module 3: Bee Species & Apiculture System Intelligence."""
from __future__ import annotations

SPECIES_DB = {
    "Heterotrigona itama": {"native": True, "stingless": True, "regions": ["Sumatra", "Kalimantan"], "youth_entry": True},
    "Tetragonula laeviceps": {"native": True, "stingless": True, "regions": ["Java", "Sumatra", "Kalimantan", "Lombok"], "youth_entry": True},
    "Tetragonula biroi": {"native": True, "stingless": True, "regions": ["Sulawesi"], "youth_entry": True},
    "Tetragonula clypearis": {"native": True, "stingless": True, "regions": ["Eastern Indonesia", "NTB"], "youth_entry": True},
    "Lepidotrigona terminata": {"native": True, "stingless": True, "regions": ["Java", "Sumatra", "Kalimantan"], "youth_entry": True},
    "Apis cerana": {"native": True, "stingless": False, "regions": ["Widespread Indonesia"], "youth_entry": True},
    "Apis dorsata": {"native": True, "stingless": False, "regions": ["Forests Indonesia"], "youth_entry": False},
    "Apis mellifera": {"native": False, "stingless": False, "regions": ["Controlled Java/Sumatra"], "youth_entry": False},
}


def validate_species_deployment(species: str, target_region: str, eco_assessment_done: bool, quarantine_cleared: bool) -> dict:
    info = SPECIES_DB.get(species)
    if not info:
        return {"approved": False, "reason": "Unknown bee species; blocked."}
    if not info["native"] and not (eco_assessment_done and quarantine_cleared):
        return {"approved": False, "reason": "Non-native species requires ecological assessment and UU 21/2019 quarantine clearance."}
    return {"approved": True, "species": species, "target_region": target_region, "stingless": info["stingless"]}
