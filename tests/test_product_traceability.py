"""QA Domains 25, 26, 27: Packaging traceability, honest labelling, beeswax/propolis safety."""
from carye_apiculture import product_handling, hive_products

def test_packaging_requires_food_grade_and_batch():
    assert product_handling.validate_packaging(True, "SYN-BAT-001", True, False)["approved"] is True
    assert product_handling.validate_packaging(False, "SYN-BAT-001", True, False)["approved"] is False
    assert product_handling.validate_packaging(True, "SYN-BAT-001", True, True)["approved"] is False

def test_therapeutic_claims_blocked():
    assert hive_products.validate_hive_product("propolis", True, 50.0)["approved"] is False
    assert hive_products.validate_hive_product("beeswax", False, 55.0)["approved"] is True
