# quickcredit-microservices

Python microservices for a QuickCredit lending POC: **identity**, **risk**, **compliance**, **decision** (orchestration), and **api-gateway** (edge proxy).

## Repository layout

```
├── identity-service/     # KYC / PAN / Aadhaar / video KYC
├── risk-service/         # CIBIL-only scoring
├── compliance-service/   # FLDG cap, cooling-off
├── decision-service/     # Calls the three services; loan approve/deny
├── api-gateway/          # Proxies /api/v1/loan/process → decision-service
├── shared-lib/           # shared_lib: models, schemas, transaction log helper
├── docker-compose.yml
└── README.md
```

Each service follows:

```
<service>/
├── app/
│   ├── main.py
│   ├── routes.py
│   ├── service.py
│   └── models.py
├── tests/
├── Dockerfile
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.10+
- Docker (optional, for `docker compose`)

## Virtual environment (required for local installs)

**Create and activate a venv at the repo root** so every `pip install` goes into `.venv`, not system Python.

**PowerShell (Windows)**

```powershell
cd path\to\DemoProj
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**bash / zsh (macOS / Linux)**

```bash
cd path/to/DemoProj
python3 -m venv .venv
source .venv/bin/activate
```

After activation, `python` and `pip` refer to `.venv`. **All commands below assume the venv is active.**

**Without activation**, prefix commands with the venv interpreter, for example:

```powershell
.\.venv\Scripts\python.exe -m pip install -e .\shared-lib
```

## Shared library

With the venv **active**, from the repo root:

```bash
pip install -e ./shared-lib
```

Then install each service’s `requirements.txt` and run `uvicorn` from **inside** that service directory (see per-service README).

## Ports (local defaults)

| Service            | Port |
|--------------------|------|
| api-gateway        | 8000 |
| identity-service   | 8001 |
| risk-service       | 8002 |
| compliance-service | 8003 |
| decision-service   | 8004 |

**Clients** usually call **api-gateway** `POST /api/v1/loan/process` (or **decision-service** directly on 8004).

## Docker Compose

From the repository root:

```bash
docker compose up --build
```

- Gateway: http://127.0.0.1:8000/docs  
- Decision: http://127.0.0.1:8004/docs  

## Tests

Use the **same activated venv** as above.

**Shared library** (from repo root):

```bash
pip install -e ./shared-lib
pip install pytest
pytest shared-lib/tests -v
```

**Each HTTP service** (still in that venv; run from that service’s folder so `app` resolves correctly):

```bash
pip install -e ./shared-lib
pip install pytest
cd identity-service && pip install -r requirements.txt && pytest tests -v
cd ../risk-service && pip install -r requirements.txt && pytest tests -v
cd ../compliance-service && pip install -r requirements.txt && pytest tests -v
cd ../decision-service && pip install -r requirements.txt && pytest tests -v
cd ../api-gateway && pip install -r requirements.txt && pytest tests -v
```

`decision-service` and `api-gateway` need `httpx` (listed in `requirements.txt`).

## Postman

See `postman/QuickCredit-POC.postman_collection.json`. Point **`gatewayUrl`** at `http://127.0.0.1:8000` when using the API gateway, or **`http://127.0.0.1:8004`** for decision-service only.
