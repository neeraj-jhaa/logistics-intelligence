from fastapi import FastAPI

app = FastAPI(
    title="Logistics Intelligence API",
    description="Intelligent Logistics Monitoring and Document Processing System",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Logistics Intelligence API is running",
        "status": "active"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
