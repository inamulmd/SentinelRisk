from typing import Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from api.services.otp_service import create_otp

from ml.inference import predict
import uuid
from database.session import SessionLocal
import os
SMTP_USER = os.getenv("SMTP_USER")



router = APIRouter(prefix="/predict", tags=["Prediction"])



# -------- Request Schema --------
#BaseModel defines the schema and validation rules for data in FastAPI, ensuring correct structure and types for requests and response
#Base is used by SQLAlchemy to define and persist database tables.
# class PredictionRequest(BaseModel): ## create a obejct here..
#     amount_log: float = Field(..., example=15.5, ge=0)
#     is_cash_out: int = Field(..., example=1, ge=0, le=10000000)
#     is_transfer: int = Field(..., example=0, ge=0, le=10000000)
#     balance_delta_orig: float = Field(..., example=2000000)
#     balance_delta_dest: float = Field(..., example=2000000)
#     transaction_type_encoded: int = Field(..., example=1)


class PredictionRequest(BaseModel):
    transaction_id: Optional[str] = None

    amount: float = Field(..., example=1800000, ge=0)
    transaction_type: str = Field(..., example="TRANSFER")

    oldbalance_org: float = Field(..., example=2500000, ge=0)
    newbalance_org: float = Field(..., example=700000, ge=0)

    oldbalance_dest: float = Field(..., example=100000, ge=0)
    newbalance_dest: float = Field(..., example=1900000, ge=0)



# -------- Response Schema --------
class PredictionResponse(BaseModel):
    decision: str
    prediction: int
    fraud_probability: float
    risk_level: str
    model_version: str
    feature_version: str
    user_email: Optional[str] = None


# -------- API Endpoint --------

@router.post("", response_model=PredictionResponse)
async def run_prediction(payload: PredictionRequest):
    try:
        # result = predict(payload.model_dump(exclude={"user_email"}))
        tx_data = payload.model_dump()

    # Ensure transaction_id exists
        tx_data["transaction_id"] = (
        tx_data.get("transaction_id") or str(uuid.uuid4())
        )

        result = predict(tx_data)

        risk = result["risk_level"]

        # Default response
        response = {
            "prediction": result["prediction"],
            "fraud_probability": result["fraud_probability"],
            "risk_level": risk,
            "model_version": result["model_version"],
            "feature_version": result["feature_version"],
            "user_email": SMTP_USER,
        }

        # ---------- DECISION LOGIC ----------
        if risk == "CHALLENGE":
            transaction_id = str(uuid.uuid4())
            db = SessionLocal()
            try:
                create_otp(transaction_id, db)
            finally:
                db.close()

            return {
                "decision": "OTP_REQUIRED",
                "transaction_id": transaction_id,
                **response
            }

        if risk == "BLOCK":
            return {
                "decision": "BLOCK",
                **response
            }

        return {
            "decision": "ALLOW",
            **response
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception:
        raise HTTPException(status_code=500, detail="Prediction failed")
