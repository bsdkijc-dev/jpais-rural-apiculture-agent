"""Module 4: Affordable Hive Design & Local Craftsmanship."""
from __future__ import annotations

HIVE_DESIGNS = {
    "stingless_modular_top": {"species_group": "Meliponini", "ergonomic_disability_friendly": True, "unit_cost_idr": 150000},
    "apis_cerana_movable_frame": {"species_group": "Apis cerana", "ergonomic_disability_friendly": True, "unit_cost_idr": 240000},
    "adat_tikung_rafter": {"species_group": "Apis dorsata", "ergonomic_disability_friendly": False, "unit_cost_idr": 120000},
}


def select_hive_design(species_group: str) -> dict:
    for name, spec in HIVE_DESIGNS.items():
        if spec["species_group"] == species_group:
            return {"design": name, **spec}
    raise ValueError(f"No validated hive design for {species_group}; single-hive-fits-all is prohibited.")
