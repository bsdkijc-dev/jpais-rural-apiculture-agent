"""Module 20: Economic Justice Policy Simulation (Scenarios A-H) & Evaluation."""
from __future__ import annotations
import json
from pathlib import Path
import pandas as pd

SCENARIOS = {
    "A": "Affordable Community Beekeeping",
    "B": "Stingless Bee Enterprise Development",
    "C": "Democratised Honey Quality Access",
    "D": "Colony Health & Survival",
    "E": "Seasonal Forage Shortage",
    "F": "Pesticide Exposure Risk",
    "G": "Youth Apiculture Services",
    "H": "Biodiversity-Compatible Apiculture",
}


def run_policy_simulations(synthetic_dir: Path, out_dir: Path) -> dict:
    pol_df = pd.read_csv(synthetic_dir / "policy_interventions.csv")
    emp_df = pd.read_csv(synthetic_dir / "youth_apiculture_employment_profiles.csv")
    ent_df = pd.read_csv(synthetic_dir / "apiculture_enterprise_scenarios.csv")

    summary = {}
    for code, title in SCENARIOS.items():
        sub = pol_df[pol_df["scenario_code"] == code]
        summary[code] = {
            "title": title,
            "simulation_runs": int(len(sub)),
            "mean_projected_jobs_delta": round(float(sub["projected_youth_jobs_delta"].mean()), 2),
            "mean_projected_income_delta_pct": round(float(sub["projected_income_delta_pct"].mean()), 2),
            "provenance": "Modelled estimate on Synthetic data (not proven causal impact)",
        }

    kpis = {
        "total_synthetic_youth_profiles": int(len(emp_df)),
        "median_synthetic_monthly_wage_idr": float(emp_df["monthly_wage_idr"].median()),
        "landless_accessible_share_pct": round(float((~emp_df["land_ownership_required"]).mean() * 100), 2),
        "mean_producer_share_retail_pct": round(float(ent_df["producer_share_retail_pct"].mean()), 2),
        "scenarios": summary,
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "policy_simulation_summary.json").write_text(json.dumps(kpis, indent=2), encoding="utf-8")
    return kpis
