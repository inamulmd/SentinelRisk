from fastapi import FastAPI
from api.routes import predict,otp
from api.routes import dashboard
import os

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="SentinelRisk API")

print(" api.main running – CORS SHOULD BE ACTIVE ")

FRONTEND_ORIGINS = os.getenv(
    "FRONTEND_ORIGINS",
    "http://localhost:5173"
).split(",")


app.add_middleware(
    CORSMiddleware,
    allow_origins=FRONTEND_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],  # allows OPTIONS, POST, GET
    allow_headers=["*"],
)




app.include_router(predict.router)
app.include_router(otp.router) 
app.include_router(dashboard.router)
#uvicorn api.main:app --reload

