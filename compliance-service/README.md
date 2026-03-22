# compliance-service

RBI-style FLDG cap and cooling-off checks.

## Local run

Create and activate the repo `.venv` at the project root once (see root `README.md`). Then:

```bash
pip install -e ../shared-lib
cd compliance-service
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8003
```
