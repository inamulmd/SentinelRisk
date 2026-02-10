from database.session import SessionLocal
from database.models import ModelRegistry
import json

MODEL_NAME = "xgboost"
MODEL_VERSION = "v1"
MODEL_PATH = "model_registry/xgboost"
FEATURE_VERSION = "v1"

with open(f"{MODEL_PATH}/metrics.json") as f:
    metrics = json.load(f)

session = SessionLocal()

record = ModelRegistry(
    model_name=MODEL_NAME,
    model_version=MODEL_VERSION,
    model_path=MODEL_PATH,
    feature_version=FEATURE_VERSION,
    roc_auc=metrics["roc_auc"],
    status="production",
)

session.add(record)
session.commit()
session.close()

print("✅ Model metadata inserted from backend")
