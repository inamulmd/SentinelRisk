import os
import json
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
import xgboost as xgb

from database.session import SessionLocal
from database.models import FeatureStoreTransaction, CleanedTransaction
from ml.artifacts.writer import save_model



from config import MODEL_REGISTRY_PATH



# -------------------------
# 1️⃣ Load training data
# -------------------------
def load_training_data():
    db = SessionLocal()
    try:
        query = (
            db.query(
                FeatureStoreTransaction.transaction_id,
                FeatureStoreTransaction.amount,
                FeatureStoreTransaction.amount_log,
                CleanedTransaction.fraud_label
            )
            .join(
                CleanedTransaction,
                FeatureStoreTransaction.transaction_id
                == CleanedTransaction.transaction_id
            )
        )

        df = pd.read_sql(query.statement, db.bind)

        X = df[["amount", "amount_log"]]
        y = df["fraud_label"]

        return X, y

    finally:
        db.close()


# -------------------------
# 2️ Candidate models
# -------------------------
def get_models():
    return {
        "fraud_lr_v1": LogisticRegression(max_iter=1000),
        "fraud_xgb_v1": xgb.XGBClassifier(
            n_estimators=200,
            max_depth=6,
            learning_rate=0.05,
            eval_metric="logloss",
            use_label_encoder=False
        ),
    }


# -------------------------
# 3️  Train + evaluate
# -------------------------
def train_and_select_best():
    X, y = load_training_data()

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        stratify=y,
        random_state=42,
    )

    results = {}

    for name, model in get_models().items():
        model.fit(X_train, y_train)

        y_prob = model.predict_proba(X_test)[:, 1]
        auc = roc_auc_score(y_test, y_prob)

        results[name] = {
            "model": model,
            "auc": auc,
        }

        print(f"📊 {name} ROC-AUC: {auc:.4f}")

    best_model_name = max(results, key=lambda k: results[k]["auc"])
    best_model = results[best_model_name]["model"]
    best_auc = results[best_model_name]["auc"]

    print(f"🏆 Best model selected: {best_model_name}")

    

    save_model(
    model_name=best_model_name,
    model=best_model,
    auc_score=best_auc
)





# -------------------------
# ENTRY POINT
# -------------------------
if __name__ == "__main__":
    train_and_select_best()
