from fastapi import FastAPI
from database import engine, Base
import models
from routers import company_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Department Employee Management API",
    version="1.0.0"
)

app.include_router(company_router.router)

@app.get("/")
def root():
    return {"status": "healthy"}