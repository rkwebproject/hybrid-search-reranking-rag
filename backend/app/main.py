
from fastapi import FastAPI
from datetime import datetime, timezone

from app.core.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    description=(
        "Hybrid Search + Reranking "
        "Retrieval Augmented Generation API"
    ),
    version=settings.APP_VERSION
)


@app.get("/")
def home():

    return {
        "message": "Hybrid Search RAG API is running",
        "version": settings.APP_VERSION,
        "status": "success"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat()
    }
