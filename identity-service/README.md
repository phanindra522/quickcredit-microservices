# identity-service

KYC: PAN, Aadhaar, simulated vault, video KYC.

## Local run

**1. Create and use a virtual environment** (from repo root, recommended):

**PowerShell (Windows)**

```powershell
cd path/to/DemoProj
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**bash / zsh (macOS / Linux)**

```bash
cd path/to/DemoProj
python3 -m venv .venv
source .venv/bin/activate
```

**2. Install dependencies** — with the venv active, `pip` installs into `.venv`:

```bash
pip install -e ./shared-lib
cd identity-service
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8001
```

**Without activating the venv**, call the venv interpreter explicitly (from repo root):

```powershell
.\.venv\Scripts\python.exe -m pip install -e .\shared-lib
.\.venv\Scripts\python.exe -m pip install -r .\identity-service\requirements.txt
cd identity-service
..\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8001
```

## Layout

- `app/main.py` — FastAPI app
- `app/routes.py` — HTTP routes
- `app/service.py` — domain logic
- `app/models.py` — re-exports shared HTTP models
