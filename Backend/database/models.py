from sqlalchemy import Column, Integer, String, Float, DateTime, JSON,Boolean
from sqlalchemy.sql import func
from .session import Base
import math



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
    transaction_id = Column(String, unique=True, index=True)

    amount = Column(Float)
    transaction_type = Column(String)

    name_orig = Column(String)
    name_dest = Column(String)

    oldbalance_org = Column(Float)
    newbalance_org = Column(Float)
    oldbalance_dest = Column(Float)
    newbalance_dest = Column(Float)

    fraud_label = Column(Integer)

    cleaned_time = Column(DateTime, server_default=func.now())




class FeatureStoreTransaction(Base):
    __tablename__ = "feature_store_transactions"

    id = Column(Integer, primary_key=True)
    transaction_id = Column(String, index=True)

    amount_log = Column(Float)

    is_cash_out = Column(Integer)
    is_transfer = Column(Integer)

    balance_delta_orig = Column(Float)
    balance_delta_dest = Column(Float)

    transaction_type_encoded = Column(Integer)

    fraud_label = Column(Integer)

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

    model_name = Column(String, nullable=False)
    model_version = Column(String, nullable=False, unique=True)

    model_path = Column(String, nullable=False)
    feature_version = Column(String, nullable=False)

    roc_auc = Column(Float, nullable=False)

    status = Column(String, nullable=False)  # staging / production / archived

    created_at = Column(DateTime, server_default=func.now())



class OTPChallenge(Base):
    __tablename__ = "otp_challenges"

    id = Column(Integer, primary_key=True)
    transaction_id = Column(String, index=True)
    otp_code = Column(String)
    expires_at = Column(DateTime)
    verified = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=func.now())




