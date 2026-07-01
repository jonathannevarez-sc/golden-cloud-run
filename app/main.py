import os

from fastapi import FastAPI

app = FastAPI(title="golden-cloud-run")


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "service": os.getenv("SERVICE_NAME", "golden-cloud-run"),
        "environment": os.getenv("ENVIRONMENT", "unknown"),
    }


@app.get("/")
def root():
    return {"message": "Hello from Golden Path FastAPI"}