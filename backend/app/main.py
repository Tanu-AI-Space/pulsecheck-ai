from fastapi import FastAPI
from app.api.routes.health import router as health_router
from app.core.config import (APP_NAME, APP_VERSION, APP_DESCRPTION)

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description=APP_DESCRPTION,
)

@app.get("/")
async def root():
    """
    Root endpoint to verify the API is running.
    """
    return {
        "message": "Welcome to PulseCheck AI API!",
        "status": "healthy",
        "version": APP_VERSION,
        "docs": "/docs",
    }

app.include_router(health_router)