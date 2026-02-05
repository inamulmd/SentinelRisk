import uuid
import pandas as pd

from database.session import SessionLocal
from database.models import RawTransaction,CleanedTransaction

# Path to raw CSV
DATA_PATH = "data/raw/creditcard.csv"
SOURCE_FILE = "creditcard.csv"


def seed_raw_transactions():
    # 1. Read CSV into DataFrame
    df = pd.read_csv(DATA_PATH)

    # 2. Create DB session
    session = SessionLocal()
    records = []

    try:
        # 3. Loop over rows (NO DB yet)
        for _, row in df.iterrows():
            record = RawTransaction(
                # id=str(uuid.uuid4()),
                transaction_id=str(uuid.uuid4()),
                raw_payload=row.to_dict(),
                source_file=SOURCE_FILE
            )
            records.append(record)

        # 4. Save ALL rows at once
        session.add_all(records)
        session.commit()

        print(f"✅ Inserted {len(records)} rows from {DATA_PATH}")

    except Exception as e:
        session.rollback()
        print("❌ Error during ingestion:", e)

    finally:
        session.close()





def clean_raw_transactions():
    db = SessionLocal()

    try:
        raw_rows = db.query(RawTransaction).yield_per(2000)
        print(f"🔍 Cleaning  raw transactions")

        cleaned_records = []

        for row in raw_rows:
            payload = row.raw_payload

            # Basic validation
            if "Amount" not in payload or "Class" not in payload:
                continue

            cleaned = CleanedTransaction(
                transaction_id=row.transaction_id,
                amount=float(payload["Amount"]),
                fraud_label=int(payload["Class"]),
            )

            cleaned_records.append(cleaned)

        db.bulk_save_objects(cleaned_records)
        db.commit()

        print(f"✅ Inserted {len(cleaned_records)} rows into cleaned_transactions")

    except Exception as e:
        db.rollback()
        print("❌ Cleaning failed:", e)
        raise

    finally:
        db.close()



if __name__ == "__main__":
    #seed_raw_transactions()
    clean_raw_transactions()



