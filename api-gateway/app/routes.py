"""Gateway routes."""

from __future__ import annotations

from fastapi import APIRouter

from app.models import LoanProcessRequest
from app.service import forward_loan_process
from shared_lib.schemas import LoanProcessResponse

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "api-gateway"}


@router.post("/api/v1/loan/process", response_model=LoanProcessResponse)
async def loan_process(body: LoanProcessRequest) -> LoanProcessResponse:
    return await forward_loan_process(body)
