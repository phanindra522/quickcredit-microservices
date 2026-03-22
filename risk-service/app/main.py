"""FastAPI entrypoint."""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.routes import router
from app.service import SCORING_POLICY_ID

logger = logging.getLogger("uvicorn.error")


@asynccontextmanager
async def lifespan(_app: FastAPI):
    logger.info(
        "risk-service loaded: scoring_policy_id=%s (if assess JSON lacks this field, "
        "another process is answering on this port)",
        SCORING_POLICY_ID,
    )
    yield


app = FastAPI(
    title="QuickCredit Risk Service",
    version="2026.1.0",
    lifespan=lifespan,
)
app.include_router(router)


@app.middleware("http")
async def scoring_policy_header(request, call_next):
    response = await call_next(request)
    response.headers["X-Scoring-Policy-Id"] = SCORING_POLICY_ID
    return response
