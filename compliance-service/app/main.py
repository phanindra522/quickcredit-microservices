"""FastAPI entrypoint."""

from fastapi import FastAPI

from app.routes import router

app = FastAPI(title="QuickCredit Compliance Service", version="2026.1.0")
app.include_router(router)
