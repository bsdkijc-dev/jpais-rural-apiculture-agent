"""Deterministic synthetic-first generator for all 28 CARYE-SBHP-NPEAEA datasets."""
from __future__ import annotations

import random
import sqlite3
from pathlib import Path
import duckdb
import pandas as pd

from .schemas import SCHEMA_REGISTRY, export_all_json_schemas

TARGETS: dict[str, int] = {
    "rural_communities": 12,
    "aggregate_youth_segments": 600,
    "aggregate_beekeeper_segments": 400,
    "apiculture_opportunity_profiles": 200,
    "bee_species_profiles": 100,
    "apiculture_system_scenarios": 200,
    "apiary_site_suitability_scenarios": 150,
    "hive_design_scenarios": 200,
    "colony_management_scenarios": 200,
    "bee_health_observation_scenarios": 200,
    "biosecurity_scenarios": 150,
    "forage_calendar_scenarios": 200,
    "honey_harvest_scenarios": 200,
    "honey_quality_scenarios": 250,
    "hive_product_scenarios": 150,
    "equipment_service_scenarios": 200,
    "pesticide_exposure_scenarios": 150,
    "product_handling_scenarios": 200,
    "apiculture_enterprise_scenarios": 250,
    "youth_apiculture_employment_profiles": 400,
    "community_apiary_infrastructure_scenarios": 150,
    "market_customer_scenarios": 200,
    "pollinator_ecology_scenarios": 200,
    "regulatory_instruments": 150,
    "regulatory_provisions": 300,
    "evidence_records": 300,
    "policy_interventions": 200,
    "evaluation_indicators": 150,
}

COMMUNITIES = [
    ("COM-01", "Desa Sintetik Rimba Lestari", "Provinsi Jawa Tengah Sintetik", "agroforestry_upland"),
    ("COM-02", "Desa Sintetik Kelulut Jaya", "Provinsi Kalimantan Barat Sintetik", "peat_forest_edge"),
    ("COM-03", "Desa Sintetik Madu Harapan", "Provinsi NTB Sintetik", "savanna_dryland"),
    ("COM-04", "Desa Sintetik Trigona Mandiri", "Provinsi Sulawesi Selatan Sintetik", "karst_agroforestry"),
    ("COM-05", "Desa Sintetik Mekar Sejahtera", "Provinsi Jawa Barat Sintetik", "peri_urban_orchard"),
    ("COM-06", "Desa Sintetik Adat Lestari", "Provinsi Jambi Sintetik", "lowland_rainforest_edge"),
    ("COM-07", "Desa Sintetik Kaliandra Asri", "Provinsi Jawa Timur Sintetik", "volcanic_slope"),
    ("COM-08", "Desa Sintetik Pesisir Hijau", "Provinsi Lampung Sintetik", "coastal_mangrove_edge"),
    ("COM-09", "Desa Sintetik Lembah Bunga", "Provinsi Sumatera Barat Sintetik", "highland_agroforestry"),
    ("COM-10", "Desa Sintetik Timor Sejati", "Provinsi NTT Sintetik", "monsoon_woodland"),
    ("COM-11", "Desa Sintetik Sagu Polinator", "Provinsi Maluku Sintetik", "island_mixed_garden"),
    ("COM-12", "Desa Sintetik Karya Muda", "Provinsi DI Yogyakarta Sintetik", "peri_urban_homestead"),
]

SPECIES_LIST = [
    ("SP-01", "Heterotrigona itama", "Kelulut Itama", "native_sumatra_kalimantan", "none", True, False),
    ("SP-02", "Tetragonula laeviceps", "Klanceng Laeviceps", "native_widespread", "none", True, False),
    ("SP-03", "Tetragonula biroi", "Klanceng Biroi", "native_sulawesi_endemic", "none", True, False),
    ("SP-04", "Tetragonula clypearis", "Klanceng Clypearis", "native_eastern_indonesia", "none", True, False),
    ("SP-05", "Lepidotrigona terminata", "Kelulut Terminata", "native_sundaland", "none", True, False),
    ("SP-06", "Apis cerana", "Lebah Unduhan Lokal", "native_indonesia", "moderate", True, False),
    ("SP-07", "Apis dorsata", "Lebah Hutan", "native_indonesia", "high_wild_only", False, False),
    ("SP-08", "Apis mellifera", "Lebah Unggul Introduksi", "introduced_requires_assessment", "moderate_high", False, False),
]

ENTERPRISE_MODELS = [
    ("EM-01", "Smallholder honey production"),
    ("EM-02", "Community honey apiary"),
    ("EM-03", "Stingless bee enterprise"),
    ("EM-04", "Hive construction"),
    ("EM-05", "Hive repair"),
    ("EM-06", "Apiary maintenance"),
    ("EM-07", "Colony management support"),
    ("EM-08", "Honey harvesting service"),
    ("EM-09", "Honey quality documentation service"),
    ("EM-10", "Honey collection and aggregation"),
    ("EM-11", "Beeswax production"),
    ("EM-12", "Propolis collection"),
    ("EM-13", "Apiculture equipment rental"),
    ("EM-14", "Protective clothing maintenance"),
    ("EM-15", "Community extraction equipment service"),
    ("EM-16", "Apiary recordkeeping"),
    ("EM-17", "Honey batch traceability"),
    ("EM-18", "Apiculture logistics coordination"),
    ("EM-19", "Apiculture training support"),
    ("EM-20", "Sustainable pollination service coordination"),
]

YOUTH_ROLES = [
    ("YR-01", "Beekeeping assistant"),
    ("YR-02", "Apiary maintenance worker"),
    ("YR-03", "Hive construction assistant"),
    ("YR-04", "Hive repair technician"),
    ("YR-05", "Colony management assistant"),
    ("YR-06", "Honey harvesting assistant"),
    ("YR-07", "Honey quality documentation assistant"),
    ("YR-08", "Honey handling and packaging assistant"),
    ("YR-09", "Beeswax processing assistant"),
    ("YR-10", "Propolis collection assistant"),
    ("YR-11", "Equipment repair assistant"),
    ("YR-12", "Enterprise administrator"),
    ("YR-13", "Apiary recordkeeping assistant"),
    ("YR-14", "Logistics assistant"),
    ("YR-15", "Seasonal flowering-resource monitoring assistant"),
    ("YR-16", "Honey traceability assistant"),
    ("YR-17", "Community training assistant"),
    ("YR-18", "Cooperative service assistant"),
    ("YR-19", "Bee health observation assistant"),
    ("YR-20", "Product sales assistant"),
]

OFFICIAL_INSTRUMENTS = [
    ("SNI 8664:2024 Madu", "SNI 8664:2024", "Badan Standardisasi Nasional (BSN)", "effective", "2024-01-01", "https://bsn.go.id", "honey_quality"),
    ("Pengumuman BPOM Registrasi Madu Murni", "RG.03.01.52.01.24.03", "BPOM RI", "effective", "2024-02-01", "https://sppirt.pom.go.id/uploads/panduan/pengumuman_madu_net.pdf", "food_registration"),
    ("Permentan Standar Usaha Pertanian", "Permentan No. 15 Tahun 2021", "Kementerian Pertanian RI", "effective", "2021-04-01", "https://balaimedan.ditjenbun.pertanian.go.id", "psah_nkv_licensing"),
    ("PerBPOM Sertifikat Pemenuhan Komitmen IRTP", "PerBPOM No. 4 Tahun 2024", "BPOM RI", "effective", "2024-01-01", "https://sppirt.pom.go.id", "irtp_processed_food"),
    ("Permen LHK Pengelolaan Perhutanan Sosial", "Permen LHK No. 9 Tahun 2021", "KLHK RI", "effective", "2021-04-01", "https://jdih.kehutanan.go.id", "social_forestry_hhbk"),
    ("Permen LHK Perhutanan Sosial pada KHDPK", "Permen LHK No. 4 Tahun 2023", "KLHK RI", "effective", "2023-03-06", "https://jdih.kehutanan.go.id", "khdpk_forestry"),
    ("UU Karantina Hewan, Ikan, dan Tumbuhan", "UU No. 21 Tahun 2019", "Pemerintah RI / Barantin", "effective", "2019-10-18", "https://karantinaindonesia.go.id", "biosecurity_quarantine"),
    ("Permentan Pendaftaran Pestisida", "Permentan No. 43 Tahun 2019", "Kementerian Pertanian RI", "effective", "2019-08-01", "https://peraturan.bpk.go.id", "pesticide_safety"),
    ("KBLI 01493 Pembibitan dan Budidaya Lebah", "OSS RBA KBLI 01493", "BKPM / OSS RI", "effective", "2021-06-01", "https://oss.go.id", "business_licensing"),
]


def _base(idx: int, prefix: str, com_idx: int, sp_idx: int) -> dict:
    com = COMMUNITIES[com_idx % len(COMMUNITIES)]
    sp = SPECIES_LIST[sp_idx % len(SPECIES_LIST)]
    return {
        "record_id": f"{prefix}-{idx:05d}",
        "community_id": com[0],
        "scenario_id": f"SCN-{(idx % 8) + 1:02d}",
        "apiary_id": f"SYN-API-{com_idx % 12 + 1:02d}-{(idx % 5) + 1:02d}",
        "hive_id": f"SYN-HIV-{(idx % 40) + 1:03d}",
        "bee_species_id": sp[0],
        "product_batch_id": f"SYN-BAT-{idx:05d}",
        "source_type": "Synthetic",
        "evidence_status": "synthetic_pilot",
        "synthetic_flag": True,
        "observation_date": f"2026-{(idx % 12) + 1:02d}-{(idx % 28) + 1:02d}",
        "geographical_scope": com[2],
        "validation_status": "validated",
        "data_quality_status": "pass",
        "legal_reference_id": f"LEG-{(idx % len(OFFICIAL_INSTRUMENTS)) + 1:03d}",
        "created_at": "2026-12-11T16:35:00+07:00",
        "updated_at": "2026-12-11T16:35:00+07:00",
    }


def generate_all_datasets(root_dir: Path, seed: int = 69) -> dict[str, pd.DataFrame]:
    rng = random.Random(seed)
    syn_dir = root_dir / "data" / "synthetic"
    out_dir = root_dir / "data" / "outputs"
    schema_dir = root_dir / "data" / "schemas"
    syn_dir.mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)
    export_all_json_schemas(schema_dir)

    datasets: dict[str, list[dict]] = {k: [] for k in TARGETS}

    for i in range(TARGETS["rural_communities"]):
        c = COMMUNITIES[i]
        row = _base(i + 1, "RC", i, i)
        row.update({
            "community_name": c[1],
            "province_fictional": c[2],
            "ecoregion": c[3],
            "youth_population_15_29": rng.randint(420, 1450),
            "landless_youth_share_pct": round(rng.uniform(35.0, 72.0), 2),
            "adat_governance_present": i % 3 == 0,
        })
        datasets["rural_communities"].append(row)

    for i in range(TARGETS["aggregate_youth_segments"]):
        row = _base(i + 1, "AYS", i, i)
        row.update({
            "age_band": rng.choice(["15-19", "20-24", "25-29"]),
            "gender_group": rng.choice(["female", "male", "diverse"]),
            "disability_inclusive_flag": i % 7 == 0,
            "landless_flag": i % 4 != 0,
            "underemployed_count": rng.randint(15, 120),
            "preferred_entry_pathway": rng.choice(["stingless_homestead", "shared_apiary", "hive_carpentry", "quality_traceability"]),
        })
        datasets["aggregate_youth_segments"].append(row)

    for i in range(TARGETS["aggregate_beekeeper_segments"]):
        row = _base(i + 1, "ABS", i, i)
        row.update({
            "beekeeper_group_type": rng.choice(["kups_forest_edge", "smallholder_coop", "women_meliponiculture", "youth_service_guild"]),
            "female_headed_share_pct": round(rng.uniform(22.0, 68.0), 2),
            "avg_colonies_per_household": round(rng.uniform(3.0, 18.0), 1),
            "middleman_dependency_pct": round(rng.uniform(15.0, 85.0), 2),
        })
        datasets["aggregate_beekeeper_segments"].append(row)

    for i in range(TARGETS["apiculture_opportunity_profiles"]):
        row = _base(i + 1, "AOP", i, i)
        row.update({
            "suitability_tier": rng.choice(["suitable_habitat", "potentially_suitable_habitat", "verified_apiary_suitability", "commercially_viable_location"]),
            "floral_score_0_100": round(rng.uniform(52.0, 94.0), 2),
            "youth_underemployment_pct": round(rng.uniform(18.0, 58.0), 2),
            "shared_forage_commons_ha": round(rng.uniform(4.0, 180.0), 2),
        })
        datasets["apiculture_opportunity_profiles"].append(row)

    for i in range(TARGETS["bee_species_profiles"]):
        sp = SPECIES_LIST[i % len(SPECIES_LIST)]
        row = _base(i + 1, "BSP", i, i)
        row.update({
            "scientific_name": sp[1],
            "common_name_id": sp[2],
            "native_status": sp[3],
            "sting_risk_level": sp[4],
            "recommended_for_landless_youth": sp[5],
            "inter_island_movement_allowed": sp[6],
        })
        datasets["bee_species_profiles"].append(row)

    for i in range(TARGETS["apiculture_system_scenarios"]):
        row = _base(i + 1, "ASS", i, i)
        row.update({
            "system_type": rng.choice(["stingless_box_hive", "apis_cerana_movable_frame", "shared_community_apiary", "adat_tikung_rafter"]),
            "shared_apiary_flag": i % 3 != 0,
            "startup_capital_idr": rng.choice([750000, 1250000, 2200000, 3500000]),
            "expected_annual_colonies": rng.randint(4, 30),
        })
        datasets["apiculture_system_scenarios"].append(row)

    for i in range(TARGETS["apiary_site_suitability_scenarios"]):
        row = _base(i + 1, "ASSS", i, i)
        row.update({
            "elevation_masl": rng.randint(25, 1150),
            "water_distance_m": rng.randint(20, 450),
            "pesticide_buffer_m": rng.randint(150, 1500),
            "ecological_sensitivity_flag": i % 5 == 0,
        })
        datasets["apiary_site_suitability_scenarios"].append(row)

    for i in range(TARGETS["hive_design_scenarios"]):
        sp = SPECIES_LIST[i % 6]
        row = _base(i + 1, "HDS", i, i)
        row.update({
            "hive_design_name": f"Modular-{sp[2].replace(' ', '-')}-V{(i % 3) + 1}",
            "target_species": sp[1],
            "local_wood_material": rng.choice(["sengon_treated", "mahoni_reclaimed", "nangka_local", "bamboo_composite"]),
            "ergonomic_disability_accessible": True,
            "unit_cost_idr": rng.choice([125000, 165000, 210000, 285000]),
        })
        datasets["hive_design_scenarios"].append(row)

    for i in range(TARGETS["colony_management_scenarios"]):
        row = _base(i + 1, "CMS", i, i)
        row.update({
            "colony_origin": rng.choice(["managed_division", "ethical_swarm_capture", "community_nursery"]),
            "wild_nest_destruction_prohibited": True,
            "queen_status": rng.choice(["active_laying", "supersedure_monitored", "newly_mated"]),
            "brood_frames_or_pots": rng.randint(4, 18),
        })
        datasets["colony_management_scenarios"].append(row)

    for i in range(TARGETS["bee_health_observation_scenarios"]):
        row = _base(i + 1, "BHOS", i, i)
        row.update({
            "evidence_tier": rng.choice(["Beekeeper observation", "Preliminary warning", "Suspected health problem", "Expert assessment", "Laboratory-confirmed diagnosis"]),
            "observed_indicator": rng.choice(["ant_intrusion", "wax_moth_webbing", "low_foraging_activity", "brood_pattern_irregular", "healthy_colony"]),
            "antibiotic_prescribed": False,
            "referral_triggered": i % 4 == 0,
        })
        datasets["bee_health_observation_scenarios"].append(row)

    for i in range(TARGETS["biosecurity_scenarios"]):
        row = _base(i + 1, "BIOS", i, i)
        row.update({
            "quarantine_check_passed": True,
            "hive_sanitation_score": round(rng.uniform(72.0, 98.0), 2),
            "colony_movement_authorized": i % 6 == 0,
        })
        datasets["biosecurity_scenarios"].append(row)

    for i in range(TARGETS["forage_calendar_scenarios"]):
        row = _base(i + 1, "FCS", i, i)
        row.update({
            "month_num": (i % 12) + 1,
            "dominant_flora_family": rng.choice(["Fabaceae_Calliandra", "Myrtaceae_Eucalyptus", "Arecaceae_Cocos", "Asteraceae_wildflower", "Rubiaceae_Coffea"]),
            "nectar_availability_index": round(rng.uniform(0.25, 0.95), 2),
            "forage_gap_risk": (i % 12) in (6, 7, 8),
        })
        datasets["forage_calendar_scenarios"].append(row)

    for i in range(TARGETS["honey_harvest_scenarios"]):
        row = _base(i + 1, "HHS", i, i)
        row.update({
            "harvest_method": rng.choice(["hygienic_suction_pump", "centrifugal_extractor", "gravity_drip_mesh"]),
            "colony_reserve_retained_pct": round(rng.uniform(25.0, 45.0), 2),
            "harvested_volume_kg": round(rng.uniform(0.8, 12.5), 2),
            "brood_damage_occurred": False,
        })
        datasets["honey_harvest_scenarios"].append(row)

    for i in range(TARGETS["honey_quality_scenarios"]):
        cat = rng.choice(["madu_hutan", "madu_budidaya", "madu_lebah_tanpa_sengat"])
        max_m = 27.5 if cat == "madu_lebah_tanpa_sengat" else 22.0
        min_d = 1.0 if cat == "madu_lebah_tanpa_sengat" else 3.0
        moisture = round(rng.uniform(17.5, max_m - 0.5), 2)
        diastase = round(rng.uniform(min_d + 0.5, 12.0), 2)
        hmf = round(rng.uniform(5.0, 35.0), 2)
        row = _base(i + 1, "HQS", i, i)
        row.update({
            "sni_category": cat,
            "verification_level": rng.choice(["field_screening", "laboratory_confirmed"]),
            "moisture_pct": moisture,
            "diastase_dn": diastase,
            "hmf_mg_kg": hmf,
            "chloramphenicol_detected": False,
            "sni_8664_2024_compliant": True,
        })
        datasets["honey_quality_scenarios"].append(row)

    for i in range(TARGETS["hive_product_scenarios"]):
        row = _base(i + 1, "HPS", i, i)
        row.update({
            "product_type": rng.choice(["beeswax", "propolis", "bee_bread", "pollination_service"]),
            "village_value_added_flag": True,
            "producer_margin_pct": round(rng.uniform(38.0, 72.0), 2),
            "therapeutic_claim_made": False,
        })
        datasets["hive_product_scenarios"].append(row)

    for i in range(TARGETS["equipment_service_scenarios"]):
        row = _base(i + 1, "ESS", i, i)
        row.update({
            "service_type": rng.choice(["hive_repair", "extractor_rental", "suction_pump_rental", "ppe_sanitation"]),
            "youth_operated_flag": True,
            "rental_fee_idr": rng.choice([25000, 40000, 65000, 100000]),
            "downtime_days": round(rng.uniform(0.0, 2.5), 1),
        })
        datasets["equipment_service_scenarios"].append(row)

    for i in range(TARGETS["pesticide_exposure_scenarios"]):
        row = _base(i + 1, "PES", i, i)
        row.update({
            "exposure_status": rng.choice(["no_exposure_detected", "suspected_exposure", "verified_contamination"]),
            "nearby_crop_type": rng.choice(["horticulture", "rice_paddy", "oil_palm_edge", "organic_agroforestry"]),
            "drift_risk_score": round(rng.uniform(0.05, 0.78), 2),
            "agent65_referral_sent": i % 3 == 0,
        })
        datasets["pesticide_exposure_scenarios"].append(row)

    for i in range(TARGETS["product_handling_scenarios"]):
        row = _base(i + 1, "PHS", i, i)
        row.update({
            "food_grade_container_used": True,
            "batch_traceability_code": f"SYN-TRC-2026-{i + 1:04d}",
            "honest_origin_labelled": True,
            "unverified_shelf_life_claim": False,
        })
        datasets["product_handling_scenarios"].append(row)

    for i in range(TARGETS["apiculture_enterprise_scenarios"]):
        em = ENTERPRISE_MODELS[i % len(ENTERPRISE_MODELS)]
        cap = rng.choice([1200000, 2500000, 4000000, 6500000])
        op = rng.choice([450000, 850000, 1400000, 2100000])
        rev = int(op * rng.uniform(1.35, 2.2))
        margin = max(rev - op, 100000)
        row = _base(i + 1, "AES", i, i)
        row.update({
            "enterprise_model_id": em[0],
            "enterprise_model_name": em[1],
            "startup_capital_idr": cap,
            "monthly_operating_cost_idr": op,
            "monthly_revenue_estimate_idr": rev,
            "producer_share_retail_pct": round(rng.uniform(55.0, 82.0), 2),
            "break_even_months": round(cap / margin, 1),
            "debt_trap_risk_flag": False,
        })
        datasets["apiculture_enterprise_scenarios"].append(row)

    for i in range(TARGETS["youth_apiculture_employment_profiles"]):
        yr = YOUTH_ROLES[i % len(YOUTH_ROLES)]
        row = _base(i + 1, "YAEP", i, i)
        row.update({
            "role_id": yr[0],
            "role_title": yr[1],
            "paid_work_flag": True,
            "monthly_wage_idr": rng.choice([2200000, 2500000, 2850000, 3200000]),
            "workdays_per_month": rng.randint(18, 24),
            "land_ownership_required": False,
            "women_accessible": True,
            "disability_accessible": True,
            "ppe_provided": True,
        })
        datasets["youth_apiculture_employment_profiles"].append(row)

    for i in range(TARGETS["community_apiary_infrastructure_scenarios"]):
        row = _base(i + 1, "CAIS", i, i)
        row.update({
            "facility_type": rng.choice(["shared_extraction_room", "youth_hive_workshop", "community_apiary_shed", "quality_screening_desk"]),
            "democratic_governance_flag": True,
            "shared_member_count": rng.randint(12, 45),
            "maintenance_fund_idr": rng.choice([1500000, 3000000, 5000000]),
        })
        datasets["community_apiary_infrastructure_scenarios"].append(row)

    for i in range(TARGETS["market_customer_scenarios"]):
        fg = rng.choice([95000, 120000, 160000, 210000])
        rt = int(fg * rng.uniform(1.2, 1.5))
        row = _base(i + 1, "MCS", i, i)
        row.update({
            "buyer_channel": rng.choice(["direct_consumer", "cooperative_aggregation", "institutional_buyer", "local_umkm"]),
            "farmgate_price_idr_per_kg": fg,
            "retail_price_idr_per_kg": rt,
            "predatory_tengkulak_bypassed": True,
        })
        datasets["market_customer_scenarios"].append(row)

    for i in range(TARGETS["pollinator_ecology_scenarios"]):
        row = _base(i + 1, "PESC", i, i)
        row.update({
            "native_pollinator_richness_index": round(rng.uniform(0.55, 0.94), 2),
            "carrying_capacity_exceeded": False,
            "habitat_connectivity_score": round(rng.uniform(0.50, 0.92), 2),
            "agent65_coordinated": True,
        })
        datasets["pollinator_ecology_scenarios"].append(row)

    for i in range(TARGETS["regulatory_instruments"]):
        inst = OFFICIAL_INSTRUMENTS[i % len(OFFICIAL_INSTRUMENTS)]
        row = _base(i + 1, "REGI", i, i)
        row.update({
            "source_type": "Official published information",
            "evidence_status": "verified_official_reference",
            "instrument_title": inst[0],
            "instrument_number_year": inst[1],
            "issuing_institution": inst[2],
            "legal_status": inst[3],
            "verified_effective_date": inst[4],
            "official_url": inst[5],
            "applicable_category": inst[6],
        })
        datasets["regulatory_instruments"].append(row)

    for i in range(TARGETS["regulatory_provisions"]):
        inst = OFFICIAL_INSTRUMENTS[i % len(OFFICIAL_INSTRUMENTS)]
        row = _base(i + 1, "REGP", i, i)
        row.update({
            "source_type": "Official published information",
            "evidence_status": "verified_official_reference",
            "instrument_id": f"REGI-{(i % len(OFFICIAL_INSTRUMENTS)) + 1:05d}",
            "article_or_clause": f"Clause-{(i % 12) + 1}",
            "compliance_requirement": f"Verified compliance pathway under {inst[1]}",
            "smallholder_barrier_level": rng.choice(["low", "medium", "high"]),
            "adat_protection_relevant": i % 3 == 0,
        })
        datasets["regulatory_provisions"].append(row)

    for i in range(TARGETS["evidence_records"]):
        row = _base(i + 1, "EVID", i, i)
        row.update({
            "claim_summary": f"Synthetic benchmark evidence record #{i + 1} for apiculture modeling",
            "evidence_provenance": "Synthetic",
            "confidence_level": rng.choice(["high", "medium"]),
            "citation_url": "https://bsn.go.id",
        })
        datasets["evidence_records"].append(row)

    scenarios = ["A", "B", "C", "D", "E", "F", "G", "H"]
    for i in range(TARGETS["policy_interventions"]):
        sc = scenarios[i % len(scenarios)]
        row = _base(i + 1, "POLI", i, i)
        row.update({
            "scenario_code": sc,
            "intervention_name": f"Policy Scenario {sc} Simulation Run #{i + 1}",
            "target_beneficiary": rng.choice(["landless_rural_youth", "women_led_households", "adat_forest_communities", "persons_with_disabilities"]),
            "projected_youth_jobs_delta": rng.randint(8, 45),
            "projected_income_delta_pct": round(rng.uniform(12.0, 48.0), 2),
            "ecological_risk_level": "low",
        })
        datasets["policy_interventions"].append(row)

    for i in range(TARGETS["evaluation_indicators"]):
        row = _base(i + 1, "EVAL", i, i)
        row.update({
            "indicator_domain": rng.choice(["employment_justice", "apiculture_production", "honey_quality", "biodiversity", "household_economics"]),
            "indicator_name": f"KPI-{(i % 25) + 1:02d}",
            "baseline_value": round(rng.uniform(10.0, 50.0), 2),
            "target_value": round(rng.uniform(55.0, 95.0), 2),
            "unit": rng.choice(["percent", "idr_monthly", "kg_per_colony", "count"]),
        })
        datasets["evaluation_indicators"].append(row)

    dfs: dict[str, pd.DataFrame] = {}
    duck_path = out_dir / "carye_apiculture.duckdb"
    sqlite_path = out_dir / "carye_apiculture.sqlite"
    if duck_path.exists():
        duck_path.unlink()
    if sqlite_path.exists():
        sqlite_path.unlink()

    con_duck = duckdb.connect(str(duck_path))
    con_sql = sqlite3.connect(str(sqlite_path))

    for name, rows in datasets.items():
        model = SCHEMA_REGISTRY[name]
        validated = [model(**r).model_dump() for r in rows]
        df = pd.DataFrame(validated)
        df.to_csv(syn_dir / f"{name}.csv", index=False, encoding="utf-8")
        con_duck.execute(f"CREATE TABLE {name} AS SELECT * FROM df")
        df.to_sql(name, con_sql, if_exists="replace", index=False)
        dfs[name] = df

    con_duck.close()
    con_sql.close()
    return dfs


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    dfs = generate_all_datasets(root)
    total = sum(len(d) for d in dfs.values())
    print(f"Generated {len(dfs)} synthetic tables, {total} total records.")
