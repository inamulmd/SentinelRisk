from sqlalchemy import Column, Integer, String, Float, DateTime, JSON
from sqlalchemy.sql import func
from .session import Base



class RawTransaction(Base):
    __tablename__ = "raw_transactions"

    id = Column(Integer, primary_key=True, index=True)
    transaction_id = Column(String, index=True,nullable=False)
    raw_payload = Column(JSON)
    source_file = Column(String)
    ingestion_time = Column(DateTime, server_default=func.now())



class CleanedTransaction(Base):
    __tablename__ = "cleaned_transactions"

    id = Column(Integer, primary_key=True)
    transaction_id = Column(String, unique=True, index=True, nullable=False)
    amount = Column(Float, nullable=False)
    fraud_label = Column(Integer, nullable=False)   # ✅ REQUIRED
    cleaned_time = Column(DateTime, server_default=func.now())


class FeatureStoreTransaction(Base):
    __tablename__ = "feature_store_transactions"

    id = Column(Integer, primary_key=True)
    transaction_id = Column(String, index=True)
    amount_log = Column(Float)
    high_risk_merchant = Column(Integer)
    age_bucket = Column(String)
    feature_version = Column(String)
    created_at = Column(DateTime, server_default=func.now())


class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True)
    transaction_id = Column(String, index=True)
    fraud_probability = Column(Float)
    decision = Column(String)
    model_version = Column(String)
    prediction_time = Column(DateTime, server_default=func.now())



class ModelRegistry(Base):
    __tablename__ = "model_registry"

    id = Column(Integer, primary_key=True)
    model_version = Column(String, unique=True)
    model_path = Column(String)
    training_data_version = Column(String)
    auc_score = Column(Float)
    status = Column(String)  # staging / production / archived
    created_at = Column(DateTime, server_default=func.now())


