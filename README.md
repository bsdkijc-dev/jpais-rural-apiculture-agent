# JPAIS Rural Apiculture Economic Justice Agent (Micro-Agent 69)

**Designation:** Community Affordable Rural Youth Agricultural Sustainable Beekeeping, Honey Production, Native Pollinator Enterprise & Apiculture Employment Agent (CARYE-SBHP-NPEAEA) v1.0  
**Programme:** JPAIS Rural Economic Justice, Poverty Reduction & Youth Employment Programme  
**Geography:** Rural and peri-urban Indonesia  

## Overview

Micro-Agent 69 is a zero-cost, synthetic-first, evidence-governed analytical and enterprise-design system that transforms rural apiculture from an informal, middleman-captured activity into a fair, ecologically restorative, living-wage youth employment ecosystem.

## Architecture

- `config/`: Controlled vocabularies, species references, SNI 8664:2024 quality indicators, and validation rules.
- `src/carye_apiculture/`: 18 modular Python components, Pydantic v2 schemas, and synthetic data generator.
- `data/schemas/`: 28 JSON Schema definitions.
- `data/synthetic/`: 28 synthetic datasets covering 12 fictional Indonesian rural communities (5,962 records; `synthetic_flag=True`).
- `data/outputs/`: DuckDB and SQLite analytical databases, policy simulation outputs, and JPAIS integration manifest.
- `notebooks/`: 8 reproducible Jupyter notebooks.
- `tests/`: 260+ automated QA tests across 40 governance, legal, ecological, food-safety, and labour-justice domains.
- `docs/` & `reports/`: 17 evidence-backed deliverables and phase audit reports.
- `site/`: Static GitHub Pages portal.

## Data Governance & Safeguards

All datasets in `data/synthetic/` are strictly fictional (`synthetic_flag=True`) and must never be presented as actual beekeeper yields, laboratory diagnoses, or household incomes. Real-world deployment, apiary inspection, sample collection, and publication require explicit human approval and community Free, Prior, and Informed Consent (FPIC).

## Quickstart

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 -m carye_apiculture.synthetic_generator
pytest -q
```
