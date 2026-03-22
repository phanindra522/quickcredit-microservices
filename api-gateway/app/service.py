"""Forward loan processing to decision-service."""

from __future__ import annotations

import os

import httpx

from shared_lib.schemas import LoanProcessRequest, LoanProcessResponse


def decision_base_url() -> str:
    return os.getenv("DECISION_SERVICE_URL", "http://127.0.0.1:8004").rstrip("/")


async def forward_loan_process(body: LoanProcessRequest) -> LoanProcessResponse:
    url = f"{decision_base_url()}/api/v1/loan/process"
    async with httpx.AsyncClient(timeout=60.0) as client:
        r = await client.post(url, json=body.model_dump(mode="json"))
        r.raise_for_status()
        data = r.json()
    return LoanProcessResponse.model_validate(data)
