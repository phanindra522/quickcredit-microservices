"""HTTP routes for identity service."""

from __future__ import annotations

from fastapi import APIRouter

from app.models import IdentityCheckRequest, IdentityCheckResponse
from app.service import run_identity_check

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "identity"}


@router.post("/api/v1/identity/check", response_model=IdentityCheckResponse)
def identity_check(body: IdentityCheckRequest) -> IdentityCheckResponse:
    r = run_identity_check(
        body.aadhaar_number,
        body.pan_number,
        body.video_kyc_status,
    )
    return IdentityCheckResponse(
        status=r.status.value,
        reason=r.reason,
        vault_verified=r.vault_verified,
        video_kyc_flag=r.video_kyc_flag,
    )
