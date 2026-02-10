import os
import json
import joblib

from config import MODEL_REGISTRY_PATH



def save_model(model_name: str, model, metrics: dict):
    model_dir = os.path.join(MODEL_REGISTRY_PATH, model_name)
    os.makedirs(model_dir, exist_ok=True)

    # Save model
    joblib.dump(model, os.path.join(model_dir, "model.pkl"))

    # Save metrics
    with open(os.path.join(model_dir, "metrics.json"), "w") as f:
        json.dump(metrics, f, indent=2)

    print(f"✅ Model artifacts saved at {model_dir}")
