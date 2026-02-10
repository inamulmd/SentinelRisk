import uuid
import pandas as pd
import math
import os

from database.session import SessionLocal
from database.models import RawTransaction,CleanedTransaction,FeatureStoreTransaction
from feature_store.feature_engineering import build_feature_store

from config import DATA_RAW_PATH
SOURCE_FILE = "paysim.csv"

CSV_FILE_PATH = os.path.join(DATA_RAW_PATH, SOURCE_FILE)




def seed_raw_transactions():
    CHUNK_SIZE = 50_000   # safe for Supabase
    session = SessionLocal()
    total_inserted = 0

    try:
        for chunk in pd.read_csv(CSV_FILE_PATH, chunksize=CHUNK_SIZE):
            records = []

            for _, row in chunk.iterrows():
                records.append(
                    RawTransaction(
                        transaction_id=str(uuid.uuid4()),
                        raw_payload=row.to_dict(),
                        source_file=SOURCE_FILE
                    )
                )

            session.bulk_save_objects(records)
            session.commit()

            total_inserted += len(records)
            print(f"✅ Inserted {total_inserted} rows so far...")

    except Exception as e:
        session.rollback()
        print("❌ Error during ingestion:", e)
        raise

    finally:
        session.close()

    print(f"🎉 Finished ingestion. Total rows inserted: {total_inserted}")
