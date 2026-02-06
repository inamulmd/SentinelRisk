import uuid
import pandas as pd
import math
import os

from database.session import SessionLocal
from database.models import RawTransaction,CleanedTransaction,FeatureStoreTransaction
from feature_store.feature_engineering import build_feature_store



BATCH_SIZE = 5000


def clean_raw_transactions():
    session = SessionLocal()
    offset = 0
    total_inserted = 0

    try:
        while True:
            # 1️⃣ Read raw rows in chunks
            raw_rows = (
                session.query(RawTransaction)
                .order_by(RawTransaction.id)
                .offset(offset)
                .limit(BATCH_SIZE)
                .all()
            )

            if not raw_rows:
                break

            cleaned_records = []

            for row in raw_rows:
                payload = row.raw_payload

                cleaned = CleanedTransaction(
                    transaction_id=row.transaction_id,
                    amount=payload.get("amount"),
                    transaction_type=payload.get("type"),

                    name_orig=payload.get("nameOrig"),
                    name_dest=payload.get("nameDest"),

                    oldbalance_org=payload.get("oldbalanceOrg"),
                    newbalance_org=payload.get("newbalanceOrig"),
                    oldbalance_dest=payload.get("oldbalanceDest"),
                    newbalance_dest=payload.get("newbalanceDest"),

                    fraud_label=payload.get("isFraud"),
                )

                cleaned_records.append(cleaned)

            # 2️⃣ Bulk insert cleaned data
            session.bulk_save_objects(cleaned_records)
            session.commit()

            total_inserted += len(cleaned_records)
            offset += BATCH_SIZE

            print(f"✅ Cleaned {total_inserted} rows so far...")

        print("🎉 Cleaning completed successfully")

    except Exception as e:
        session.rollback()
        print("❌ Cleaning failed:", e)

    finally:
        session.close()
