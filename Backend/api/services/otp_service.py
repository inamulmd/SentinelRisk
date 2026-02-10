import random
import logging
import os
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from database.models import OTPChallenge
from api.services.email_service import send_otp_email
SMTP_USER = os.getenv("SMTP_USER")


logger = logging.getLogger(__name__)


# ---------- OTP GENERATION ----------
def generate_otp() -> str:
    return str(random.randint(100000, 999999))


# ---------- CREATE OTP ----------
def create_otp(transaction_id: str, email:str, db: Session) -> None:
    otp = generate_otp()

    record = OTPChallenge(
        transaction_id=transaction_id,
        otp_code=otp,  #  plain OTP
        expires_at=datetime.utcnow() + timedelta(minutes=5),
        verified=False
    )

    try:
        db.add(record)
        db.commit()
        db.refresh(record)
    except Exception:
        db.rollback()
        raise

    send_otp_email(email, otp)

    logger.info(f"OTP generated for transaction {transaction_id}")

    # DEV ONLY (for testing)
    print(f"[DEV OTP] Transaction={transaction_id}, OTP={otp}")


# ---------- VERIFY OTP ----------
def verify_otp(transaction_id: str, otp_code: str, db: Session) -> bool:
    record = (
        db.query(OTPChallenge)
        .filter(
            OTPChallenge.transaction_id == transaction_id,
            OTPChallenge.verified == False
        )
        .first()
    )

    #  No OTP record
    if not record:
        return False

    #  Expired (UTC vs UTC – FIXED)
    if record.expires_at < datetime.utcnow():
        return False

    #  OTP mismatch
    if record.otp_code != otp_code:
        return False

    #  Mark verified
    record.verified = True
    db.commit()

    logger.info(f"OTP verified for transaction {transaction_id}")
    return True
