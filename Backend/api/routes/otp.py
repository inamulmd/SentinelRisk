from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from database.session import SessionLocal
from api.services.otp_service import verify_otp

router = APIRouter(prefix="/otp", tags=["OTP"])


class OTPVerifyRequest(BaseModel):
    transaction_id: str
    otp_code: str


@router.post("/verify")
def verify_otp_endpoint(payload: OTPVerifyRequest):
    db = SessionLocal()
    success = verify_otp(
        transaction_id=payload.transaction_id,
        otp_code=payload.otp_code,
        db=db
    )
    db.close()

    if not success:
        raise HTTPException(status_code=400, detail="Invalid or expired OTP")

    return {"status": "OTP_VERIFIED"}
