# risk-service

CIBIL-only risk scoring.

## Policy

- **`cibil_score` is `null` or omitted, or `0`** → `REJECTED` (composite `0`). There is no utility-bill or “thin-file” uplift.
- **Every assess response** includes `"scoring_policy_id": "cibil_only_v2"` and response header **`X-Scoring-Policy-Id: cibil_only_v2`**. If your JSON has no `scoring_policy_id` (or mentions “Thin-file” / utilities), **you are not talking to this codebase** — another process is still bound to port **8002**.

### Windows: replace whatever is on port 8002

From the repo root, with `.venv` already set up (`pip install -e ./shared-lib`):

```powershell
.\scripts\start-risk-local.ps1
```

Then verify:

```powershell
Invoke-RestMethod http://127.0.0.1:8002/health
Invoke-RestMethod http://127.0.0.1:8002/api/v1/risk/assess -Method POST -ContentType application/json -Body '{"cibil_score":null,"monthly_income":45000}'
```

The assess body must include `"scoring_policy_id":"cibil_only_v2"` and `"status":"REJECTED"`.

## Local run

Create and activate the repo `.venv` at the project root once (see root `README.md`). Then:

```bash
pip install -e ../shared-lib
cd risk-service
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8002
```
