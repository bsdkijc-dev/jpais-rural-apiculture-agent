"""QA Domains 19, 20, 21, 22, 23, 24: SNI 8664:2024 moisture, HMF, diastase, lab integrity, food safety."""
import pandas as pd
from pathlib import Path
from carye_apiculture import honey_quality

ROOT = Path(__file__).resolve().parents[1]

def test_sni_8664_2024_stingless_vs_apis():
    assert honey_quality.validate_sni_8664_2024("madu_lebah_tanpa_sengat", 26.0, 2.0, 30.0, False, "laboratory_confirmed")["compliant"] is True
    assert honey_quality.validate_sni_8664_2024("madu_budidaya", 26.0, 4.0, 30.0, False, "laboratory_confirmed")["compliant"] is False

def test_chloramphenicol_always_blocks():
    assert honey_quality.validate_sni_8664_2024("madu_hutan", 20.0, 5.0, 20.0, True, "laboratory_confirmed")["compliant"] is False

def test_visual_inspection_cannot_prove_purity():
    assert honey_quality.validate_sni_8664_2024("madu_hutan", 20.0, 5.0, 20.0, False, "visual_inspection")["compliant"] is False

def test_synthetic_honey_quality_rows_valid():
    df = pd.read_csv(ROOT / "data/synthetic/honey_quality_scenarios.csv")
    assert (df["chloramphenicol_detected"] == False).all()
    assert df["sni_8664_2024_compliant"].all()
