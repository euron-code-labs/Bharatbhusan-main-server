# AI Patient Summarization – Backend

FastAPI backend scaffold: health, summary endpoint, RBAC, audit logging, mock provider.

## Run

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate   # Windows
# source .venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

- API: http://localhost:8000
- OpenAPI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Tests

```bash
cd backend
pip install -r requirements.txt
pytest tests/ -v
```

## Environment

Optional `.env` in `backend/`:

- `LOG_LEVEL=INFO`
- `HOST=0.0.0.0`
- `PORT=8000`
- `ENVIRONMENT=development`

## Summary endpoint

- `POST /v1/patients/{patient_id}/summary`  
- Header: `X-User-Role: LCM | RN | ADMIN`  
- LCM persona: allow LCM or ADMIN. RN persona: allow RN or ADMIN. Else 403.
