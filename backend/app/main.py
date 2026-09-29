from fastapi import FastAPI

from app.config import settings

app = FastAPI(
    title="BidVision API",
    version="0.1.0",
    docs_url="/docs" if settings.enable_docs else None,
    redoc_url=None,
    openapi_url="/openapi.json" if settings.enable_docs else None,
)


@app.get("/api/health")
def health():
    return {"status": "ok"}