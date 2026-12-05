from fastapi import FastAPI
from sqlalchemy import text

from app.database.connection import engine
from app.api.documents import router as documents_router

app = FastAPI(
    title="Intelligent Logistics Monitoring System",
    description="Logistics document processing and shipment monitoring API",
    version="1.0.0",
)


@app.get("/")
def root():
    return {"message": "Logistics Monitoring API is running"}


@app.get("/health")
def health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {"status": "healthy", "database": "connected"}

    except Exception:
        return {"status": "unhealthy", "database": "disconnected"}


app.include_router(documents_router)
