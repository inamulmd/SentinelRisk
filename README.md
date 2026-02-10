## Fraud Detection Platform (SentinelRisk)

A production-style, end-to-end fraud detection system that ingests transaction data, performs feature engineering, applies Machine Learning models, and makes risk-aware decisions (ALLOW / BLOCK / CHALLENGE).

This project is designed to reflect real-world fraud detection pipelines used by banks, fintechs, and payment platforms, not a toy ML notebook.

### Problem Statement

Fraud detection systems must balance two conflicting goals:

Stop fraudulent transactions

Avoid blocking legitimate users

A simple binary classifier is not enough.

This platform solves that by:

Predicting fraud probability

Applying risk-based decisioning

Supporting monitoring, retraining, and drift detection

Being extensible to real-time streaming pipelines

### Core Capabilities
### Machine Learning–Driven Risk Scoring

Trains fraud models using engineered features

Performs online inference via API

Supports model evaluation, explanation, and retraining

Tracks model versions in a registry

⚙️ Feature Engineering Pipeline

Raw transaction data → cleaned → feature store

Centralized feature definitions

Same features used for training and inference (no skew)

### Risk-Based Decision Engine

Instead of just “fraud / not fraud”, transactions are categorized as:

ALLOW → low risk

BLOCK → high confidence fraud

CHALLENGE → requires additional verification (extensible)

This mirrors real banking systems.



### Model Lifecycle Management

Model registry with versioning

Evaluation & explainability modules

Drift detection

Automated retraining support

### Streaming-Ready Architecture

Kafka-style producer/consumer modules

Designed for real-time ingestion

Can be extended to event-driven fraud detection

### End-to-End System Flow

Transaction Ingestion

Batch upload or API-based ingestion

Data Cleaning

Validation & normalization

Feature Engineering

Transform raw data into model-ready features

ML Inference

Predict fraud probability

Decision Engine

ALLOW / BLOCK / CHALLENGE

Monitoring

Metrics, alerts, drift detection

Model Iteration

Retraining and redeployment

### Key Modules Explained
api/

FastAPI application

Prediction, monitoring, and ingestion routes

Dependency injection and schema validation

database/

SQLAlchemy ORM models

Session and persistence logic

Central storage for transactions, features, predictions

feature_store/

Feature engineering logic

Ensures training–serving consistency

YAML-based feature definitions

ml/

Model training and inference

Evaluation metrics

Explainability (feature importance, SHAP-ready)

Drift detection and retraining workflows

monitoring/

System and model metrics

Alert hooks for abnormal behavior

streaming/

Producer/consumer interfaces

Future-ready real-time fraud detection

model_registry/

Versioned trained models

Enables safe promotion and rollback

### Example Use Case

A transaction is ingested

Features are computed

Model predicts fraud probability = 0.87

Risk engine marks transaction as BLOCK

Metrics are updated

Model performance is monitored over time

### Why This Project Is Different

This project demonstrates:

System thinking, not just ML

Clear separation of concerns

Production-ready architecture

End-to-end ML lifecycle

Monitoring and drift awareness

Extensibility to real-time systems

This is how fraud detection works in industry.

### Future Enhancements

Real-time Kafka integration

Advanced explainability dashboards

Human-in-the-loop review for CHALLENGE cases

Cloud deployment (Docker + Kubernetes)

Role-based access for analysts

Auto model promotion based on metrics

### Setup (High Level)
pip install -r requirements.txt


Configure environment variables in .env, then:

python api/main.py
