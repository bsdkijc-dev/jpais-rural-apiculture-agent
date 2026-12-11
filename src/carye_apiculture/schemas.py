"""Pydantic v2 schemas and JSON Schema exporter for all 28 CARYE-SBHP-NPEAEA datasets."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Literal, Type
from pydantic import BaseModel, Field


SourceType = Literal[
    "Synthetic",
    "Official published information",
    "Verified field observation",
    "Laboratory result",
    "Modelled estimate",
    "Scenario assumption",
    "Expert-validated information",
]


class CommonRecord(BaseModel):
    record_id: str
    community_id: str
    scenario_id: str
    apiary_id: str
    hive_id: str
    bee_species_id: str
    product_batch_id: str
    source_type: SourceType = "Synthetic"
    evidence_status: str = "synthetic_pilot"
    synthetic_flag: bool = True
    observation_date: str
    geographical_scope: str
    validation_status: str = "validated"
    data_quality_status: str = "pass"
    legal_reference_id: str
    created_at: str
    updated_at: str


class RuralCommunity(CommonRecord):
    community_name: str
    province_fictional: str
    ecoregion: str
    youth_population_15_29: int = Field(ge=0)
    landless_youth_share_pct: float = Field(ge=0, le=100)
    adat_governance_present: bool


class AggregateYouthSegment(CommonRecord):
    age_band: str
    gender_group: str
    disability_inclusive_flag: bool
    landless_flag: bool
    underemployed_count: int = Field(ge=0)
    preferred_entry_pathway: str


class AggregateBeekeeperSegment(CommonRecord):
    beekeeper_group_type: str
    female_headed_share_pct: float = Field(ge=0, le=100)
    avg_colonies_per_household: float = Field(ge=0)
    middleman_dependency_pct: float = Field(ge=0, le=100)


class ApicultureOpportunityProfile(CommonRecord):
    suitability_tier: Literal["suitable_habitat", "potentially_suitable_habitat", "verified_apiary_suitability", "commercially_viable_location"]
    floral_score_0_100: float = Field(ge=0, le=100)
    youth_underemployment_pct: float = Field(ge=0, le=100)
    shared_forage_commons_ha: float = Field(ge=0)


class BeeSpeciesProfile(CommonRecord):
    scientific_name: str
    common_name_id: str
    native_status: str
    sting_risk_level: str
    recommended_for_landless_youth: bool
    inter_island_movement_allowed: bool


class ApicultureSystemScenario(CommonRecord):
    system_type: str
    shared_apiary_flag: bool
    startup_capital_idr: int = Field(ge=0)
    expected_annual_colonies: int = Field(ge=0)


class ApiarySiteSuitabilityScenario(CommonRecord):
    elevation_masl: int = Field(ge=0)
    water_distance_m: int = Field(ge=0)
    pesticide_buffer_m: int = Field(ge=0)
    ecological_sensitivity_flag: bool


class HiveDesignScenario(CommonRecord):
    hive_design_name: str
    target_species: str
    local_wood_material: str
    ergonomic_disability_accessible: bool
    unit_cost_idr: int = Field(ge=0)


class ColonyManagementScenario(CommonRecord):
    colony_origin: Literal["managed_division", "ethical_swarm_capture", "community_nursery"]
    wild_nest_destruction_prohibited: bool = True
    queen_status: str
    brood_frames_or_pots: int = Field(ge=0)


class BeeHealthObservationScenario(CommonRecord):
    evidence_tier: Literal[
        "Beekeeper observation",
        "Preliminary warning",
        "Suspected health problem",
        "Expert assessment",
        "Laboratory-confirmed diagnosis",
    ]
    observed_indicator: str
    antibiotic_prescribed: bool = False
    referral_triggered: bool


class BiosecurityScenario(CommonRecord):
    quarantine_check_passed: bool
    hive_sanitation_score: float = Field(ge=0, le=100)
    colony_movement_authorized: bool


class ForageCalendarScenario(CommonRecord):
    month_num: int = Field(ge=1, le=12)
    dominant_flora_family: str
    nectar_availability_index: float = Field(ge=0, le=1)
    forage_gap_risk: bool


class HoneyHarvestScenario(CommonRecord):
    harvest_method: str
    colony_reserve_retained_pct: float = Field(ge=0, le=100)
    harvested_volume_kg: float = Field(ge=0)
    brood_damage_occurred: bool = False


class HoneyQualityScenario(CommonRecord):
    sni_category: Literal["madu_hutan", "madu_budidaya", "madu_lebah_tanpa_sengat"]
    verification_level: Literal["field_screening", "laboratory_confirmed"]
    moisture_pct: float = Field(ge=0, le=100)
    diastase_dn: float = Field(ge=0)
    hmf_mg_kg: float = Field(ge=0)
    chloramphenicol_detected: bool = False
    sni_8664_2024_compliant: bool


class HiveProductScenario(CommonRecord):
    product_type: Literal["beeswax", "propolis", "bee_bread", "pollination_service"]
    village_value_added_flag: bool
    producer_margin_pct: float = Field(ge=0, le=100)
    therapeutic_claim_made: bool = False


class EquipmentServiceScenario(CommonRecord):
    service_type: str
    youth_operated_flag: bool
    rental_fee_idr: int = Field(ge=0)
    downtime_days: float = Field(ge=0)


class PesticideExposureScenario(CommonRecord):
    exposure_status: Literal["suspected_exposure", "verified_contamination", "no_exposure_detected"]
    nearby_crop_type: str
    drift_risk_score: float = Field(ge=0, le=1)
    agent65_referral_sent: bool


class ProductHandlingScenario(CommonRecord):
    food_grade_container_used: bool
    batch_traceability_code: str
    honest_origin_labelled: bool
    unverified_shelf_life_claim: bool = False


class ApicultureEnterpriseScenario(CommonRecord):
    enterprise_model_id: str
    enterprise_model_name: str
    startup_capital_idr: int = Field(ge=0)
    monthly_operating_cost_idr: int = Field(ge=0)
    monthly_revenue_estimate_idr: int = Field(ge=0)
    producer_share_retail_pct: float = Field(ge=0, le=100)
    break_even_months: float = Field(ge=0)
    debt_trap_risk_flag: bool


class YouthApicultureEmploymentProfile(CommonRecord):
    role_id: str
    role_title: str
    paid_work_flag: bool = True
    monthly_wage_idr: int = Field(ge=0)
    workdays_per_month: int = Field(ge=1, le=31)
    land_ownership_required: bool = False
    women_accessible: bool = True
    disability_accessible: bool = True
    ppe_provided: bool = True


class CommunityApiaryInfrastructureScenario(CommonRecord):
    facility_type: str
    democratic_governance_flag: bool
    shared_member_count: int = Field(ge=1)
    maintenance_fund_idr: int = Field(ge=0)


class MarketCustomerScenario(CommonRecord):
    buyer_channel: Literal["direct_consumer", "cooperative_aggregation", "institutional_buyer", "local_umkm"]
    farmgate_price_idr_per_kg: int = Field(ge=0)
    retail_price_idr_per_kg: int = Field(ge=0)
    predatory_tengkulak_bypassed: bool


class PollinatorEcologyScenario(CommonRecord):
    native_pollinator_richness_index: float = Field(ge=0, le=1)
    carrying_capacity_exceeded: bool
    habitat_connectivity_score: float = Field(ge=0, le=1)
    agent65_coordinated: bool = True


class RegulatoryInstrument(CommonRecord):
    instrument_title: str
    instrument_number_year: str
    issuing_institution: str
    legal_status: str
    verified_effective_date: str
    official_url: str
    applicable_category: str


class RegulatoryProvision(CommonRecord):
    instrument_id: str
    article_or_clause: str
    compliance_requirement: str
    smallholder_barrier_level: Literal["low", "medium", "high"]
    adat_protection_relevant: bool


class EvidenceRecord(CommonRecord):
    claim_summary: str
    evidence_provenance: SourceType
    confidence_level: Literal["high", "medium", "low"]
    citation_url: str


class PolicyIntervention(CommonRecord):
    scenario_code: Literal["A", "B", "C", "D", "E", "F", "G", "H"]
    intervention_name: str
    target_beneficiary: str
    projected_youth_jobs_delta: int
    projected_income_delta_pct: float
    ecological_risk_level: Literal["low", "medium", "high"]


class EvaluationIndicator(CommonRecord):
    indicator_domain: str
    indicator_name: str
    baseline_value: float
    target_value: float
    unit: str


SCHEMA_REGISTRY: dict[str, Type[CommonRecord]] = {
    "rural_communities": RuralCommunity,
    "aggregate_youth_segments": AggregateYouthSegment,
    "aggregate_beekeeper_segments": AggregateBeekeeperSegment,
    "apiculture_opportunity_profiles": ApicultureOpportunityProfile,
    "bee_species_profiles": BeeSpeciesProfile,
    "apiculture_system_scenarios": ApicultureSystemScenario,
    "apiary_site_suitability_scenarios": ApiarySiteSuitabilityScenario,
    "hive_design_scenarios": HiveDesignScenario,
    "colony_management_scenarios": ColonyManagementScenario,
    "bee_health_observation_scenarios": BeeHealthObservationScenario,
    "biosecurity_scenarios": BiosecurityScenario,
    "forage_calendar_scenarios": ForageCalendarScenario,
    "honey_harvest_scenarios": HoneyHarvestScenario,
    "honey_quality_scenarios": HoneyQualityScenario,
    "hive_product_scenarios": HiveProductScenario,
    "equipment_service_scenarios": EquipmentServiceScenario,
    "pesticide_exposure_scenarios": PesticideExposureScenario,
    "product_handling_scenarios": ProductHandlingScenario,
    "apiculture_enterprise_scenarios": ApicultureEnterpriseScenario,
    "youth_apiculture_employment_profiles": YouthApicultureEmploymentProfile,
    "community_apiary_infrastructure_scenarios": CommunityApiaryInfrastructureScenario,
    "market_customer_scenarios": MarketCustomerScenario,
    "pollinator_ecology_scenarios": PollinatorEcologyScenario,
    "regulatory_instruments": RegulatoryInstrument,
    "regulatory_provisions": RegulatoryProvision,
    "evidence_records": EvidenceRecord,
    "policy_interventions": PolicyIntervention,
    "evaluation_indicators": EvaluationIndicator,
}


def export_all_json_schemas(output_dir: Path) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    for name, model in SCHEMA_REGISTRY.items():
        path = output_dir / f"{name}.schema.json"
        path.write_text(json.dumps(model.model_json_schema(), indent=2), encoding="utf-8")
        paths.append(path)
    return paths
