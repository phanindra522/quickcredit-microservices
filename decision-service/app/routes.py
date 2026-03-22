"""HTTP routes for decision orchestration."""

from __future__ import annotations

from fastapi import APIRouter

from app.models import LoanProcessRequest, LoanProcessResponse
from app.service import orchestrate_loan_process

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "decision"}


@router.post("/api/v1/loan/process", response_model=LoanProcessResponse)
async def loan_process(body: LoanProcessRequest) -> LoanProcessResponse:
    return await orchestrate_loan_process(body)
