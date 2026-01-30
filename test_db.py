from db import SessionLocal
from models import CBAMEmissionFactor

db = SessionLocal()

rows = db.query(CBAMEmissionFactor).limit(5).all()

for r in rows:
    print(r.hs_code, r.description, r.intensity_2026)

db.close()
