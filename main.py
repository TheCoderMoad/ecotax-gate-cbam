from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from engine import calculate_cbam_tax

app = FastAPI(
    title="EcoTax-Gate CBAM API",
    version="0.1",
    description="""
    Business-grade EU CBAM carbon tax calculation API (2026).

    - Uses official EU default emission factors
    - Designed for importers, logistics platforms, and AI agents
    """
)

class CBAMRequest(BaseModel):
    hs_code: str = Field(
        ...,
        example="25232900",
        description="HS code of the imported product"
    )
    weight_kg: float = Field(
        ...,
        example=5000,
        description="Net weight in kilograms"
    )
    country: str = Field(
        default="Default/Global",
        example="Default/Global"
    )
    ets_price_eur: float = Field(
        default=90,
        example=90,
        description="EU ETS price per tCO2e (EUR)"
    )

@app.get("/health", summary="Health check")
def health_check():
    return {"status": "ok"}

@app.post(
    "/cbam/calculate",
    summary="Calculate EU CBAM carbon tax",
    description="""
    Calculates embedded emissions and CBAM tax liability
    using EU default emission factors (2026).

    Returns a structured, audit-ready response suitable
    for customs systems and AI agents.
    """
)
def calculate_cbam(req: CBAMRequest):
    try:
        return calculate_cbam_tax(
            hs_code=req.hs_code,
            weight_kg=req.weight_kg,
            country=req.country,
            ets_price_eur=req.ets_price_eur
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
