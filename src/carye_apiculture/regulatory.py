"""Module 1: Indonesian Apiculture Regulatory & Legal Empowerment Observatory."""
from __future__ import annotations

STATUTORY_GATE_RULES = {
    "pure_honey_psah": {
        "authority": "Kementerian Pertanian RI (Ditjen PKH)",
        "instruments": ["PP No. 86 Tahun 2019", "Permentan No. 15 Tahun 2021", "Pengumuman BPOM RG.03.01.52.01.24.03"],
        "effective_date": "2024-02-01",
        "note": "Madu & Madu Sarang (Kategori 11.5) are PSAH; BPOM no longer accepts new registrations.",
    },
    "formulated_honey_irtp": {
        "authority": "BPOM RI / Dinas Kesehatan Kab/Kota",
        "instruments": ["PerBPOM No. 4 Tahun 2024", "PerBPOM No. 13 Tahun 2023"],
        "effective_date": "2024-01-01",
        "note": "Formulated/processed honey falls under BPOM MD or SPP-IRT.",
    },
    "quality_standard": {
        "authority": "Badan Standardisasi Nasional (BSN)",
        "instruments": ["SNI 8664:2024 Madu"],
        "effective_date": "2024-01-01",
        "note": "Covers madu hutan, madu budidaya, madu lebah tanpa sengat; adds trehalulosa & conductivity.",
    },
    "social_forestry_adat": {
        "authority": "KLHK RI",
        "instruments": ["Permen LHK No. 9 Tahun 2021", "Permen LHK No. 4 Tahun 2023"],
        "effective_date": "2021-04-01",
        "note": "Protects HHBK forest honey & Hutan Adat KUPS access (35-year term).",
    },
    "quarantine": {
        "authority": "Badan Karantina Indonesia",
        "instruments": ["UU No. 21 Tahun 2019"],
        "effective_date": "2019-10-18",
        "note": "Regulates colony movement and quarantine diseases (e.g., American Foulbrood).",
    },
}


def check_regulatory_pathway(product_form: str, land_status: str) -> dict:
    if product_form not in {"pure_honey", "comb_honey", "formulated_honey"}:
        raise ValueError("Unsupported product_form; blocked by regulatory gate.")
    reg = STATUTORY_GATE_RULES["formulated_honey_irtp"] if product_form == "formulated_honey" else STATUTORY_GATE_RULES["pure_honey_psah"]
    forestry = STATUTORY_GATE_RULES["social_forestry_adat"] if land_status in {"forest_edge", "adat_forest"} else None
    return {
        "allowed": True,
        "food_registration": reg,
        "quality_standard": STATUTORY_GATE_RULES["quality_standard"],
        "forestry_pathway": forestry,
        "oss_kbli": "01493 (Pembibitan dan Budidaya Lebah)",
    }
