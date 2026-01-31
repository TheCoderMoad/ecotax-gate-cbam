import pandas as pd
from services.emission_service import get_emission_factor

# Load CBAM default values once
CBAM_DATA = pd.read_csv("cbam_default_values_2026.csv")
def calculate_cbam_tax(
    hs_code: str,
    weight_kg: float,
    country: str = "Default/Global",
    ets_price_eur: float = 90  # default to 90
):
    factor = get_emission_factor(hs_code, country)

    if not factor:
        return {"error": "Emission factor not found"}

    weight_tonnes = weight_kg / 1000
    embedded_emissions = weight_tonnes * factor.intensity_2026
    tax_due = embedded_emissions * ets_price_eur

    return {
        "request": {
            "hs_code": hs_code,
            "weight_kg": weight_kg,
            "country": country,
            "ets_price_eur": ets_price_eur
        },
        "result": {
            "embedded_emissions_tco2e": round(embedded_emissions, 3),
            "emission_factor_tco2e_per_t": factor.intensity_2026,
            "ets_price_eur": ets_price_eur,
            "tax_due_eur": round(tax_due, 2)
        },
        "metadata": {
            "unit": "tCO2e/t",
            "emission_source": factor.source,
            "confidence_level": "DEFAULT_VALUE_USED",
            "legal_reference": "Regulation (EU) 2023/956 – Annex III",
            "next_action": "Include in CBAM quarterly report"
        }
    }

