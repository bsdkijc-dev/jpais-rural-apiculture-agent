"""QA Domains 16, 36, 37: Seasonal forage, biodiversity safeguards, wild pollinator carrying capacity."""
from carye_apiculture import biodiversity, forage

def test_forage_prohibits_invasive_and_monoculture():
    assert forage.assess_forage_calendar(8, False, False)["approved"] is True
    assert forage.assess_forage_calendar(8, True, False)["approved"] is False
    assert forage.assess_forage_calendar(8, False, True)["approved"] is False

def test_ecological_commons_graph_has_agent65():
    g = biodiversity.build_ecological_commons_graph()
    assert "Agent_65_Pollinator_Biodiversity" in g.nodes

def test_carrying_capacity_gate():
    assert biodiversity.check_carrying_capacity(20, 25)["approved"] is True
    assert biodiversity.check_carrying_capacity(30, 25)["approved"] is False
