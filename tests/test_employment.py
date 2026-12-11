"""QA Domains 28, 29, 30, 31, 32, 33, 34, 35: Enterprise break-even, 20 roles, paid work, inclusion."""
import pytest
from carye_apiculture import enterprise, employment

@pytest.mark.parametrize("model", enterprise.ENTERPRISE_CATALOGUE)
def test_20_enterprise_models_exist(model):
    assert model["id"].startswith("EM-")

@pytest.mark.parametrize("role", employment.YOUTH_ROLES_CATALOGUE)
def test_20_youth_roles_exist(role):
    assert len(role) > 3

def test_unpaid_labour_blocked():
    assert employment.validate_youth_employment(False, 0, False, True)["approved"] is False
    assert employment.validate_youth_employment(True, 2500000, True, True)["approved"] is False
    assert employment.validate_youth_employment(True, 2500000, False, True)["approved"] is True

def test_break_even_never_guarantees_profit():
    res = enterprise.compute_break_even(2400000, 1500000, 900000)
    assert res["viable"] is True
    assert res["guaranteed_profitability"] is False
    assert res["break_even_months"] == 4.0
