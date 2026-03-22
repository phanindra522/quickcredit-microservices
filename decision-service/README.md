# decision-service

Orchestrates **identity-service** → **risk-service** → **compliance-service** and returns approve/deny with a privacy-safe transaction log.

## Local run

Requires identity (8001), risk (8002), compliance (8003) running, or set URLs via env.

Create and activate the repo `.venv` at the project root once (see root `README.md`). Then:

```bash
pip install -e ../shared-lib
cd decision-service
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8004
```

## Environment

- `IDENTITY_SERVICE_URL` (default `http://127.0.0.1:8001`)
- `RISK_SERVICE_URL` (default `http://127.0.0.1:8002`)
- `COMPLIANCE_SERVICE_URL` (default `http://127.0.0.1:8003`)
