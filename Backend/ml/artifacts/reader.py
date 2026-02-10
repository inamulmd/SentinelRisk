import os
import joblib

MODEL_REGISTRY_PATH = "model_registry"


def load_model(model_name: str):
    model_path = os.path.join(
        MODEL_REGISTRY_PATH,
        model_name,
        "model.pkl"
    )
    return joblib.load(model_path)
