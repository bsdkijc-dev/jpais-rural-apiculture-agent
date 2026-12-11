"""Module 14: Equitable Apiculture Enterprise & Cooperative Business Design (20 Models)."""
from __future__ import annotations

ENTERPRISE_CATALOGUE = [
    {"id": f"EM-{i:02d}", "name": name}
    for i, name in enumerate(
        [
            "Smallholder honey production",
            "Community honey apiary",
            "Stingless bee enterprise",
            "Hive construction",
            "Hive repair",
            "Apiary maintenance",
            "Colony management support",
            "Honey harvesting service",
            "Honey quality documentation service",
            "Honey collection and aggregation",
            "Beeswax production",
            "Propolis collection",
            "Apiculture equipment rental",
            "Protective clothing maintenance",
            "Community extraction equipment service",
            "Apiary recordkeeping",
            "Honey batch traceability",
            "Apiculture logistics coordination",
            "Apiculture training support",
            "Sustainable pollination service coordination",
        ],
        start=1,
    )
]


def compute_break_even(startup_capital_idr: float, monthly_revenue_idr: float, monthly_cost_idr: float) -> dict:
    net = monthly_revenue_idr - monthly_cost_idr
    if net <= 0:
        return {"viable": False, "break_even_months": None, "guaranteed_profitability": False}
    return {"viable": True, "break_even_months": round(startup_capital_idr / net, 2), "guaranteed_profitability": False}
