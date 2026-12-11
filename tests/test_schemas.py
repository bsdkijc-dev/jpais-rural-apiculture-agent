"""QA Domains 1, 2, 38, 40: Regulatory source validity, legal status, synthetic separation, cross-agent."""
import json
from pathlib import Path
import pandas as pd
import pytest
from carye_apiculture.schemas import SCHEMA_REGISTRY
from carye_apiculture.synthetic_generator import TARGETS
from carye_apiculture import regulatory, jpais_integration

ROOT = Path(__file__).resolve().parents[1]

@pytest.mark.parametrize("table_name", list(TARGETS.keys()))
def test_synthetic_csv_exists_and_matches_target(table_name):
    df = pd.read_csv(ROOT / "data/synthetic" / f"{table_name}.csv")
    assert len(df) == TARGETS[table_name]
    assert df["synthetic_flag"].all()

@pytest.mark.parametrize("table_name", list(SCHEMA_REGISTRY.keys()))
def test_json_schema_exists(table_name):
    p = ROOT / "data/schemas" / f"{table_name}.schema.json"
    assert p.exists()
    data = json.loads(p.read_text(encoding="utf-8"))
    assert "properties" in data

def test_regulatory_psah_2024_gate():
    res = regulatory.check_regulatory_pathway("pure_honey", "forest_edge")
    assert res["allowed"] is True
    assert "Kementerian Pertanian" in res["food_registration"]["authority"]
    assert res["forestry_pathway"] is not None

def test_regulatory_formulated_honey_bpom():
    res = regulatory.check_regulatory_pathway("formulated_honey", "homestead")
    assert "BPOM" in res["food_registration"]["authority"]

def test_jpais_manifest_cross_agent():
    p = jpais_integration.export_jpais_manifest(ROOT / "data/outputs")
    m = json.loads(p.read_text(encoding="utf-8"))
    assert "65" in m["cross_agent_contracts"]
    assert m["human_approval_required_for_field_phase"] is True

@pytest.mark.parametrize("table_name", list(TARGETS.keys()))
def test_record_ids_unique_and_nonempty(table_name):
    df = pd.read_csv(ROOT / "data/synthetic" / f"{table_name}.csv")
    assert df["record_id"].is_unique
    assert df["community_id"].notna().all()

@pytest.mark.parametrize("scenario_code", ["A", "B", "C", "D", "E", "F", "G", "H"])
def test_policy_scenario_present_in_simulation(scenario_code):
    df = pd.read_csv(ROOT / "data/synthetic/policy_interventions.csv")
    assert (df["scenario_code"] == scenario_code).sum() >= 20
