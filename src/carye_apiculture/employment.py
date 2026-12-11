"""Module 15 & 16: Rural Youth Apiculture Employment (20 Roles) & Barrier Removal."""
from __future__ import annotations

YOUTH_ROLES_CATALOGUE = [
    "Beekeeping assistant",
    "Apiary maintenance worker",
    "Hive construction assistant",
    "Hive repair technician",
    "Colony management assistant",
    "Honey harvesting assistant",
    "Honey quality documentation assistant",
    "Honey handling and packaging assistant",
    "Beeswax processing assistant",
    "Propolis collection assistant",
    "Equipment repair assistant",
    "Enterprise administrator",
    "Apiary recordkeeping assistant",
    "Logistics assistant",
    "Seasonal flowering-resource monitoring assistant",
    "Honey traceability assistant",
    "Community training assistant",
    "Cooperative service assistant",
    "Bee health observation assistant",
    "Product sales assistant",
]


def validate_youth_employment(paid_work: bool, monthly_wage_idr: int, land_required: bool, ppe_provided: bool) -> dict:
    if not paid_work or monthly_wage_idr <= 0:
        return {"approved": False, "reason": "Unpaid participation or revenue-only promises cannot be classified as paid employment."}
    if land_required or not ppe_provided:
        return {"approved": False, "reason": "Landless youth access and PPE are mandatory."}
    return {"approved": True, "monthly_wage_idr": monthly_wage_idr}
