from fastapi import FastAPI
from app.Accounts.routers import router as account_router

app = FastAPI(title="FastAPI Backend")

@app.get("/")
def root():
    return{"msg":"Wellcome to the E-Commerece API"}

app.include_router(account_router, prefix="/api/account",tags=["Account"])
