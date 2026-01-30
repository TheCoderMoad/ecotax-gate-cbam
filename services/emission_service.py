from sqlalchemy.orm import Session
from db import SessionLocal
from models import CBAMEmissionFactor

def get_emission_factor(hs_code: str, country: str = "Default/Global"):
    db: Session = SessionLocal()
    try:
        record = (
            db.query(CBAMEmissionFactor)
            .filter(
                CBAMEmissionFactor.hs_code == hs_code,
                CBAMEmissionFactor.country == country
            )
            .first()
        )
        return record
    finally:
        db.close()
