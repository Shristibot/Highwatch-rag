
from fastapi import FastAPI

from app.api.sync import router as sync_router
from app.api.query import router as query_router

app = FastAPI(
    title="HiWatch-Rag",
    description="A Google Drive-powered RAG system for document-based question answering.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to HiWatch-Rag API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# Register API routers
app.include_router(sync_router)
app.include_router(query_router)
