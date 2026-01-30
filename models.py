from sqlalchemy import Column, Integer, String, Float
from db import Base

class CBAMEmissionFactor(Base):
    __tablename__ = "cbam_emission_factors"

    id = Column(Integer, primary_key=True, index=True)
    hs_code = Column(String(8), index=True, nullable=False)
    country = Column(String, default="Default/Global")
    description = Column(String)
    intensity_2026 = Column(Float, nullable=False)
    unit = Column(String, default="tCO2e/t")
    source = Column(String, default="EU_CBAM_Default_2026")
