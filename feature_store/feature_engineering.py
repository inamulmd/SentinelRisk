import math
from database.session import SessionLocal
from database.models import CleanedTransaction, FeatureStoreTransaction

BATCH_SIZE = 1000
from config import FEATURE_VERSION



def build_feature_store(max_rows=1_000_000):
    session = SessionLocal()
    offset =session.query(FeatureStoreTransaction).count()
    total_inserted = offset

    try:
        while total_inserted < max_rows:
            rows = (
                session.query(CleanedTransaction)
                .order_by(CleanedTransaction.id)
                .offset(offset)
                .limit(BATCH_SIZE)
                .all()
            )

            if not rows:
                break

            features = []

            for row in rows:
                amount_log = math.log1p(row.amount) if row.amount else 0.0

                is_cash_out = 1 if row.transaction_type == "CASH_OUT" else 0
                is_transfer = 1 if row.transaction_type == "TRANSFER" else 0

                balance_delta_orig = (row.oldbalance_org or 0) - (row.newbalance_org or 0)
                balance_delta_dest = (row.newbalance_dest or 0) - (row.oldbalance_dest or 0)

                tx_type_encoded = (
                    1 if row.transaction_type == "CASH_OUT"
                    else 2 if row.transaction_type == "TRANSFER"
                    else 0
                )

                feature = FeatureStoreTransaction(
                    transaction_id=row.transaction_id,
                    amount_log=amount_log,
                    is_cash_out=is_cash_out,
                    is_transfer=is_transfer,
                    balance_delta_orig=balance_delta_orig,
                    balance_delta_dest=balance_delta_dest,
                    transaction_type_encoded=tx_type_encoded,
                    fraud_label=row.fraud_label,
                    feature_version=FEATURE_VERSION,
                )

                features.append(feature)

            session.bulk_save_objects(features)
            session.commit()

            session.expunge_all()   # free ORM memory
            session.close()         # close DB connection
            session = SessionLocal()  # reopen fresh connection

            total_inserted += len(features)
            offset += BATCH_SIZE

            print(f"✅ Features built for {total_inserted} rows...")

        print("🎉 Feature store build completed")

    except Exception as e:
        session.rollback()
        print("❌ Feature store failed:", e)

    finally:
        session.close()
