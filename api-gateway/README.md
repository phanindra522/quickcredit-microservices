# api-gateway

Public HTTP entry. Forwards `POST /api/v1/loan/process` to **decision-service**.

## Local run

Create and activate the repo `.venv` at the project root once (see root `README.md`). Then:

```bash
pip install -e ../shared-lib
cd api-gateway
pip install -r requirements.txt
# decision-service on 8004 (and downstream services)
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## Environment

- `DECISION_SERVICE_URL` (default `http://127.0.0.1:8004`)
