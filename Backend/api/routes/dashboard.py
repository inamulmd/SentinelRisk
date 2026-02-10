from fastapi import APIRouter

from sqlalchemy import func, case
from database.session import SessionLocal
from database.models import Prediction

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/metrics")
def get_dashboard_metrics():
    db = SessionLocal()
    try:

        total = db.query(func.count(Prediction.id)).scalar()
        blocked = db.query(func.count(Prediction.id))\
            .filter(Prediction.decision == "BLOCK").scalar()

        otp_required = db.query(func.count(Prediction.id))\
            .filter(Prediction.decision == "OTP_REQUIRED").scalar()

        allowed = db.query(func.count(Prediction.id))\
            .filter(Prediction.decision == "ALLOW").scalar()

        db.close()

    

        return {
            "total_transactions": total,
            "blocked": blocked,
            "otp_required": otp_required,
            "allowed": allowed,
        }
    
    except Exception as e:
        return {
            "error": "Failed to fetch metrics",
            "details": str(e)
        }  



    


# ---------- TREND (chart) ----------
@router.get("/trend")
def get_fraud_trend():
    db = SessionLocal()
    try:

        rows = (
            db.query(
                func.date(Prediction.prediction_time).label("date"),
                func.sum(case((Prediction.decision == "BLOCK", 1), else_=0)).label("blocked"),
                func.sum(case((Prediction.decision == "OTP_REQUIRED", 1), else_=0)).label("otp"),
                func.sum(case((Prediction.decision == "ALLOW", 1), else_=0)).label("allowed"),
            )
            .group_by(func.date(Prediction.prediction_time))
            .order_by(func.date(Prediction.prediction_time))
            .all()
        )

        db.close()

        return [
            {
                "date": str(r.date),
                "blocked": int(r.blocked),
                "otp": int(r.otp),
                "allowed": int(r.allowed),
            }
            for r in rows
        ]
    
    except Exception as e:
        return []