# AI Email Generator — Backend

Flask API that generates emails using Google Gemini. Deployed separately from
the frontend.

## Endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | `/` | Service info / basic health |
| GET | `/api/health` | Health check |
| POST | `/api/generate` | Generates an email. Body: `{emailType, recipient, tone, length, additionalDetails}` |

## Local setup

```bash
pip install -r requirements.txt
cp .env.example .env   # then add your real GEMINI_API_KEY
python app.py
```

Runs on `http://127.0.0.1:5000` by default.

## Production

Run with Gunicorn, e.g.:

```bash
gunicorn app:app
```

See the deployment guide provided alongside this project for exact Render
settings.
