import csv
from db import SessionLocal
from models import CBAMEmissionFactor

CSV_FILE = "cbam_default_values_2026.csv"

def load_csv():
    db = SessionLocal()

    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            record = CBAMEmissionFactor(
                hs_code=row["hs_code"],
                description=row["description"],
                intensity_2026=float(row["intensity_2026"]),
                unit="tCO2e/t",
                source="EU_CBAM_Default_2026"
            )
            db.add(record)

        db.commit()
        db.close()

    print("✅ CBAM default values loaded into database")

if __name__ == "__main__":
    load_csv()
