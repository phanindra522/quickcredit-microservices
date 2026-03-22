"""FastAPI entrypoint."""

from fastapi import FastAPI

from app.routes import router

app = FastAPI(
    title="QuickCredit Decision Service",
    description="Orchestrates identity, risk, and compliance HTTP calls.",
    version="2026.1.0",
)
app.include_router(router)
