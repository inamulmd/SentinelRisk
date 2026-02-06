# ml/train.py

import os
import json
import joblib
import pandas as pd
import numpy as np

from sqlalchemy import text
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, classification_report
import xgboost as xgb

from database.session import SessionLocal
from database.models import CleanedTransaction, FeatureStoreTransaction,ModelRegistry


# -------------------------
# CONFIG
# -------------------------

from config import FEATURE_VERSION
MAX_ROWS = 100_000
from config import MODEL_REGISTRY_PATH         



# -------------------------
# 1️ Load feature data
# -------------------------
# def load_feature_data(limit=MAX_ROWS):
#     """
#     Load features from feature_store_transactions table
#     """
#     session = SessionLocal()

#     query = text("""
#         SELECT
#             amount_log,
#             is_cash_out,
#             is_transfer,
#             balance_delta_orig,
#             balance_delta_dest,
#             transaction_type_encoded,
#             fraud_label
#         FROM feature_store_transactions
#         WHERE feature_version = :feature_version
#         LIMIT :limit
#     """)

#     df = pd.read_sql(
#         query,
#         session.bind,
#         params={
#             "feature_version": FEATURE_VERSION,
#             "limit": limit
#         }
#     )

#     session.close()

#     print(f" Loaded {len(df)} feature rows")
#     return df


DATA_PATH = "data/features/feature.csv"
MODEL_REGISTRY_PATH = "model_registry"



# 1️ Load feature data

def load_feature_data():
    df = pd.read_csv(DATA_PATH)
    return df


# 2️ Split data
from sklearn.model_selection import train_test_split

def split_data(df, test_size=0.2, random_state=42):
    #  DROP rows where label is missing
    df = df.dropna(subset=["fraud_label"]) # important hai yeh

    X = df.drop(columns=["fraud_label"])
    y = df["fraud_label"].astype(int)

    X_train, X_val, y_train, y_val = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y   # ✅ now SAFE
    )

    return X_train, X_val, y_train, y_val


# -------------------------
# Train Logistic Regression
# -------------------------
def train_logistic(X_train, y_train):
    model = LogisticRegression(
        max_iter=500,
        n_jobs=-1,
        class_weight="balanced"
    )

    model.fit(X_train, y_train)
    print("Logistic Regression trained")
    return model


# -------------------------
#  Train XGBoost
# -------------------------
def train_xgboost(X_train, y_train):
    model = xgb.XGBClassifier(
        n_estimators=200,
        max_depth=6,
        learning_rate=0.1,
        subsample=0.8,
        colsample_bytree=0.8,
        eval_metric="auc",
        tree_method="hist"
    )

    model.fit(X_train, y_train)
    print(" XGBoost trained")
    return model


# -------------------------
# 5 Evaluate model
# -------------------------
def evaluate_model(model, X_val, y_val):
    y_pred_proba = model.predict_proba(X_val)[:, 1]
    auc = roc_auc_score(y_val, y_pred_proba)

    return {
        "roc_auc": auc,
        "model": model
    }


# -------------------------
# 6 Select best model
# -------------------------
def select_best_model(results):
    best_name = max(results, key=lambda k: results[k]["roc_auc"])
    best_result = results[best_name]

    print(f" Best model: {best_name} | AUC={best_result['roc_auc']:.4f}")
    return best_name, best_result



# 7 Save model artifacts

def save_model_artifacts(model_name, model, metrics):
    model_path = os.path.join(MODEL_REGISTRY_PATH, model_name)
    os.makedirs(model_path, exist_ok=True)

    joblib.dump(model, f"{model_path}/model.pkl")

    with open(f"{model_path}/metrics.json", "w") as f:
        json.dump(metrics, f, indent=2)

    print(f" Model saved at {model_path}")



def register_model_metadata(model_name, metrics):
  
    session = SessionLocal()

    record = ModelRegistry(
        model_name=model_name,
        model_version="v1",
        model_path=f"model_registry/{model_name}",
        feature_version=FEATURE_VERSION,
        roc_auc=metrics["roc_auc"],
        status="production"
    )

    session.add(record)
    session.commit()
    session.close()

    print("✅ Model metadata registered in DB")

    with open(f"{MODEL_REGISTRY_PATH}/latest_model.json", "w") as f:
        json.dump(record, f, indent=2)

    print(" Model metadata registered")


def run_training():
    print(" Loading data...")
    df = load_feature_data()   #  DataFrame only

    print("✂ Splitting data...")
    X_train, X_val, y_train, y_val = split_data(df)

    print(" Training Logistic Regression...")
    log_model = train_logistic(X_train, y_train)
    log_metrics = evaluate_model(log_model, X_val, y_val)

    print(" Training XGBoost...")
    xgb_model = train_xgboost(X_train, y_train)
    xgb_metrics = evaluate_model(xgb_model, X_val, y_val)

    print(f"Logistic AUC: {log_metrics['roc_auc']:.4f}")
    print(f"XGBoost  AUC: {xgb_metrics['roc_auc']:.4f}")
    #  Collect results properly
    results = {
    "logistic": {
        "model": log_model,
        "roc_auc": log_metrics["roc_auc"]
    },
    "xgboost": {
        "model": xgb_model,
        "roc_auc": xgb_metrics["roc_auc"]
    }
  }

    best_name, best_result = select_best_model(results)

    save_model_artifacts(
        best_name,
        best_result["model"],
        {"roc_auc": best_result["roc_auc"]}
    )

    register_model_metadata(
        best_name,
        {"roc_auc": best_result["roc_auc"]}
    )






if __name__ == "__main__":
     run_training()

    
