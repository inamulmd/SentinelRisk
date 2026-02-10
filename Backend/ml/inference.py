# ml/inference.py

import joblib
import numpy as np
from sqlalchemy.orm import Session

from database.session import SessionLocal
from database.models import ModelRegistry


from feature_store.feature_logic import compute_transaction_features

def adjust_probability(prob, features):
    """
    Business-rule based probability adjustment
    Used ONLY to push borderline cases into OTP (CHALLENGE)
    """

    # CASH_OUT with noticeable balance drain → OTP candidate
    if (
        features["is_cash_out"] == 1
        and prob >= 0.004
        and prob < 0.05
    ):
        return max(prob, 0.01)   # force CHALLENGE

    # TRANSFER with large movement → OTP candidate
    if (
        features["is_transfer"] == 1
        and abs(features["balance_delta_orig"]) >= 30000
        and prob >= 0.003
        and prob < 0.05
    ):
        return max(prob, 0.01)

    return prob


def risk_level(prob: float) -> str:
    if prob >= 0.015:
        return "BLOCK"
    elif prob >= 0.005:
        return "CHALLENGE"
    elif prob >= 0.003:
        return "REVIEW"
    elif prob >= 0.001:
        return "MONITOR"
    else:
        return "ALLOW"



def get_production_model(db: Session):
    """
    Fetch the latest production model from model_registry table
    """
    return (
        db.query(ModelRegistry)
        .filter(ModelRegistry.status == "production")
        .order_by(ModelRegistry.created_at.desc())
        .first()
    )


def load_model():
    """
    Load model artifact from disk using model_registry entry
    """
    db = SessionLocal()
    try:
        record = get_production_model(db)

        if not record:
            raise RuntimeError("No production model found in registry")

        model = joblib.load(record.model_path + "/model.pkl")

        return model, record

    finally:
        db.close()


def predict(raw_tx: dict):
    """
    features: dict with engineered features (v1)
    returns: prediction + probability
    """
    print("RAW TX:", raw_tx)
    
    features = compute_transaction_features(raw_tx)
    print("ENGINEERED FEATURES:", features)
    model, record = load_model()

    # IMPORTANT: order must match training
    feature_vector = np.array([
        features["amount_log"],
        features["is_cash_out"],
        features["is_transfer"],
        features["balance_delta_orig"],
        features["balance_delta_dest"],
        features["transaction_type_encoded"],
    ]).reshape(1, -1)


    

    probability = model.predict_proba(feature_vector)[0][1]
    probability = adjust_probability(probability, features)
   
    # prediction = int(probability >= 0.0002)


    risk = risk_level(probability)
    # prediction = 1 if risk == "BLOCK" else 0
    prediction = int(probability >= 0.01)

    

    return {
        "prediction": prediction,
        "fraud_probability": float(probability),
        "risk_level": risk,
        "model_version": record.model_version,
        "feature_version": record.feature_version,
    }

   
