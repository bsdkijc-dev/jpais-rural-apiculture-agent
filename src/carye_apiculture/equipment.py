"""Module 11: Affordable Apiculture Equipment & Youth Technical Services."""
from __future__ import annotations


def evaluate_equipment_service(service_type: str, rental_fee_idr: int, phase_read_only: bool = False) -> dict:
    if phase_read_only:
        return {"purchase_allowed": False, "reason": "Equipment purchase is blocked during read-only/design phases."}
    return {"purchase_allowed": True, "service_type": service_type, "rental_fee_idr": rental_fee_idr}
