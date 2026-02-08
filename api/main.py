from fastapi import FastAPI
from api.routes import predict,otp

app = FastAPI(title="SentinelRisk API")

app.include_router(predict.router)
app.include_router(otp.router) 
#uvicorn api.main:app --reload

