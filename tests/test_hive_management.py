"""QA Domains 7, 8, 9, 10, 11, 12, 17, 18: Hive design, colony management, wild protection, harvesting."""
import pytest
from carye_apiculture import hive_design, colony_management, harvesting, equipment

@pytest.mark.parametrize("group", ["Meliponini", "Apis cerana", "Apis dorsata"])
def test_species_specific_hive_designs(group):
    res = hive_design.select_hive_design(group)
    assert res["species_group"] == group

def test_single_hive_unknown_species_raises():
    with pytest.raises(ValueError):
        hive_design.select_hive_design("UnknownBee")

def test_wild_nest_destruction_blocked():
    res = colony_management.validate_colony_sourcing("managed_division", True, True)
    assert res["approved"] is False

def test_untrained_transfer_blocked():
    res = colony_management.validate_colony_sourcing("managed_division", False, False)
    assert res["approved"] is False

def test_harvest_reserve_safeguard():
    assert harvesting.check_harvest_readiness(25.0, False)["approved"] is True
    assert harvesting.check_harvest_readiness(10.0, False)["approved"] is False
    assert harvesting.check_harvest_readiness(30.0, True)["approved"] is False

def test_equipment_purchase_blocked_in_readonly():
    assert equipment.evaluate_equipment_service("hive_repair", 50000, phase_read_only=True)["purchase_allowed"] is False
