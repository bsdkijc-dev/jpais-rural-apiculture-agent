"""QA Domains 3, 4, 5, 6: Bee species ID, native/introduced, movement safeguards, site suitability."""
import pytest
from carye_apiculture import species, opportunity

@pytest.mark.parametrize("sp_name", [
    "Heterotrigona itama", "Tetragonula laeviceps", "Tetragonula biroi",
    "Tetragonula clypearis", "Lepidotrigona terminata", "Apis cerana"
])
def test_native_species_approved(sp_name):
    res = species.validate_species_deployment(sp_name, "Indonesia", False, False)
    assert res["approved"] is True

def test_non_native_blocked_without_assessment():
    res = species.validate_species_deployment("Apis mellifera", "Sulawesi", False, False)
    assert res["approved"] is False

def test_unknown_species_blocked():
    res = species.validate_species_deployment("Bombus terrestris", "Java", True, True)
    assert res["approved"] is False

def test_opportunity_suitability_tiers():
    assert opportunity.classify_opportunity(80, 30, 300, True) == "commercially_viable_location"
    assert opportunity.classify_opportunity(80, 30, 50, True) == "potentially_suitable_habitat"
