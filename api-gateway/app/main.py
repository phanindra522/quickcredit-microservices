"""FastAPI entrypoint — public edge."""

from fastapi import FastAPI

from app.routes import router

app = FastAPI(
    title="QuickCredit API Gateway",
    description="Proxies loan processing to decision-service.",
    version="2026.1.0",
)
app.include_router(router)
