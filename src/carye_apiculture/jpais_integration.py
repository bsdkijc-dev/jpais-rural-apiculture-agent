"""JPAIS Integration & Cross-Agent Interoperability Specification."""
from __future__ import annotations
import json
from pathlib import Path


def export_jpais_manifest(out_dir: Path) -> Path:
    manifest = {
        "agent_id": 69,
        "agent_code": "CARYE-SBHP-NPEAEA",
        "version": "1.0.0",
        "jpais_targets": {
            "qdrant_collection": "jpais_agent69_apiculture_regulations",
            "neo4j_graph": "jpais_agent69_pollinator_enterprise_kg",
            "duckdb_warehouse": "data/outputs/carye_apiculture.duckdb",
        },
        "cross_agent_contracts": {
            "21": "Agricultural value chains",
            "31": "Shared community infrastructure",
            "53": "Rural youth apprenticeship",
            "57": "Food processing and preservation",
            "59": "Market access and direct-to-buyer models",
            "60": "Cooperative finance",
            "63": "Soil health and sustainable land management",
            "64": "Local seed systems and flowering-plant resources",
            "65": "Pollinator protection and native biodiversity (owner)",
            "66": "Agroforestry and native tree restoration",
            "67": "Aquaculture landscape/water interface",
            "68": "Livestock and animal husbandry interface",
        },
        "human_approval_required_for_field_phase": True,
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    p = out_dir / "jpais_integration_manifest.json"
    p.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return p
