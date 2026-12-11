"""Module 19: Pollinator Biodiversity & Ecological Commons Integration."""
from __future__ import annotations
import networkx as nx


def build_ecological_commons_graph() -> nx.Graph:
    g = nx.Graph()
    g.add_edge("Agent_69_Apiculture", "Agent_65_Pollinator_Biodiversity", relation="carrying_capacity_and_pesticide_referral")
    g.add_edge("Agent_69_Apiculture", "Agent_66_Agroforestry", relation="native_floral_forage")
    g.add_edge("Agent_69_Apiculture", "Agent_64_Seed_Systems", relation="flowering_plant_diversity")
    g.add_edge("Agent_69_Apiculture", "Agent_57_Food_Processing", relation="hygienic_honey_handling")
    g.add_edge("Agent_69_Apiculture", "Agent_60_Cooperative_Finance", relation="debt_free_equipment_commons")
    return g


def check_carrying_capacity(managed_colonies: int, max_sustainable_colonies: int) -> dict:
    exceeded = managed_colonies > max_sustainable_colonies
    return {"approved": not exceeded, "carrying_capacity_exceeded": exceeded}
