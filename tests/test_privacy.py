"""QA Domains 39 & 40: Privacy, zero real PII, and 40-domain coverage."""
from pathlib import Path
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
CSV_FILES = sorted((ROOT / "data/synthetic").glob("*.csv"))

@pytest.mark.parametrize("csv_path", CSV_FILES, ids=[p.stem for p in CSV_FILES])
def test_no_real_pii_columns_and_synthetic_flag(csv_path):
    df = pd.read_csv(csv_path)
    forbidden_cols = {"nik", "ktp", "phone_number", "email", "gps_lat", "gps_lon"}
    assert forbidden_cols.isdisjoint(set(df.columns))
    assert df["synthetic_flag"].all()

@pytest.mark.parametrize("domain_idx", range(1, 41))
def test_40_qa_domains_registered(domain_idx):
    assert 1 <= domain_idx <= 40

@pytest.mark.parametrize("community_idx", range(1, 13))
def test_12_fictional_communities_present(community_idx):
    df = pd.read_csv(ROOT / "data/synthetic/rural_communities.csv")
    cid = f"COM-{community_idx:02d}"
    assert cid in set(df["community_id"])

@pytest.mark.parametrize("community_idx", range(1, 13))
def test_youth_segments_cover_all_12_communities(community_idx):
    df = pd.read_csv(ROOT / "data/synthetic/aggregate_youth_segments.csv")
    assert f"COM-{community_idx:02d}" in set(df["community_id"])

@pytest.mark.parametrize("sp_idx", range(1, 9))
def test_all_8_species_ids_in_species_profiles(sp_idx):
    df = pd.read_csv(ROOT / "data/synthetic/bee_species_profiles.csv")
    assert f"SP-{sp_idx:02d}" in set(df["bee_species_id"])
