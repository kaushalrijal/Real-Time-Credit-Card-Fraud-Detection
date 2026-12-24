## Realtime Credit Card Fraud Detection

Adaptive, real-time credit card fraud detection with a FastAPI service, a Redis-backed background worker, SHAP-based explanations, and optional LLM-driven analyst summaries. The API returns a decision immediately; if a transaction is flagged as fraud, it is enqueued for background processing (LLM explanation and, optionally, email notification).

## Project Organization

```
realtime_credit_card_fraud_detection/
├── LICENSE
├── README.md
├── Makefile
├── configs/
│   └── model1.yaml
├── models/
│   ├── feature_engineering.pkl
│   └── fraud_model_SMOTE.joblib
├── notebooks/
├── requirements.txt
└── src/
    ├── api/
    │   ├── main.py
    │   ├── routes/
    │   │   ├── health_router.py
    │   │   └── predict_router.py
    │   └── services/
    │       ├── model_service.py
    │       ├── shap_service.py
    │       └── notification_service.py
    ├── config/
    │   └── settings.py
    ├── worker/
    │   ├── queue.py
    │   ├── worker.py
    │   ├── tasks.py
    │   ├── llm.py
    │   └── email.py (optional)
    └── models/ ... (training code)
```

---

## Requirements

- Python 3.10+ (3.13 works)
- pip
- Redis Server (for background jobs)

## 📥 Download Model File

This repository does **not** include the trained model due to size limitations.  
Please download the model manually and place it in the correct folder.

### **🔗 Download Link**
👉 [Click here to download the model](https://drive.google.com/file/d/1pGxxsKQgke74WRusf14PANakACWE1aeO/view?usp=sharing)

### **📂 File Location**
After downloading, place the file here:

```
project-root/
└── src/api/models/
    └── fraud_model_SMOTE_improved.joblib
```


The application will not run correctly unless the model is placed in this directory.


## Quickstart

### 1) Clone and set up Python

```bash
git clone https://github.com/fuseai-fellowship/Real-Time-Credit-Card-Fraud-Detection.git
cd Real-Time-Credit-Card-Fraud-Detection

python -m venv env
# macOS/Linux
source env/bin/activate
# Windows PowerShell
env\Scripts\Activate.ps1

pip install -r requirements.txt
```

### 2) Start Redis

- macOS (Homebrew):
  ```bash
  brew install redis
  brew services start redis
  redis-cli ping # expect PONG
  ```

- Docker (any OS):
  ```bash
  docker run --name redis -p 6379:6379 -d redis:7-alpine
  ```

- Windows (without Docker):
  - Use WSL + Ubuntu and follow Linux instructions, or install Redis for Windows port.

If you run Redis on a different host/port, set `REDIS__URL` accordingly, e.g. `redis://localhost:6379/0`.

### 3) Run the background worker

RQ forks by default. On macOS, if you see a fork-safety crash, either export the env var or use a simple (non-forking) worker as shown.

```bash
# Option A: Default worker
python -m src.worker_files.worker_utils

# Option B (macOS dev): avoid forking
# Edit src/worker/worker.py to use SimpleWorker or run with:
# OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES python -m src.worker.worker
```

### 4) Run the API

```bash
uvicorn src.api.main:app --reload --port 8000
```

Open `http://localhost:8000/docs` for Swagger UI.

### 5) Test prediction and background enqueue

POST to `/api/v1/predict` with a transaction payload (IEEE-CIS-like schema). The API returns e.g.:

```json
{
  "prediction_score": 0.82,
  "isFraud": 1,
  "shap_values": { "TransactionAmt": 0.12, "C13": -0.3, "...": 0.01 },
  "alert_job_id": "<rq-job-id>"
}
```

If `isFraud == 1`, the worker will generate an LLM explanation in the background. By default, it prints to the worker console and includes the explanation in the job result.

---

## Configuration

Runtime configuration is centralized in `src/config/settings.py` using pydantic-settings. Environment variables use double-underscore nesting, e.g. `REDIS__URL`.

Common settings:
- `APP__ENVIRONMENT` (default: local)
- `REDIS__URL` (default: `redis://localhost:6379`)

LLM (optional, for explanations in the worker):
- `LLM__API_KEY` – your provider key
- `LLM__MODEL` – e.g. `gpt-4o-mini` or a Groq-compatible model
- `LLM__BASE_URL` – optional base URL if using an OpenAI-compatible endpoint

Email (optional, when you enable email sending):
- `EMAIL__ENABLED` (default: false)
- `EMAIL__SMTP_HOST`, `EMAIL__SMTP_PORT`
- `EMAIL__USERNAME`, `EMAIL__PASSWORD`
- `EMAIL__FROM_ADDRESS`, `EMAIL__TO_ADDRESS`

Keep secrets in your `.env` file (see `.env.example`) or environment, never in source files. `.env` and `.env.local` are gitignored.

---

## Background processing flow

- API route `POST /api/v1/predict` computes a score and SHAP values.
- If `isFraud == 1`, it enqueues a job to the `fraud-alerts` queue:
  - Worker runs `process_fraud_alert(transaction, score, shap_values)`
  - Worker generates an LLM explanation (`src/worker_files/llm.py`)
  - Optionally sends an email (`src/worker_files/email_utils.py`) when enabled

To view results during development:
- Watch the worker terminal for prints (the explanation text is printed).
- Or fetch job results by ID using RQ utilities or `rq-dashboard`.

---

## LLM integration (developer-ready)

The worker builds a concise, feature-attribution-driven prompt from SHAP values and transaction context. It calls an OpenAI-compatible API client and returns a structured object: `{ text, parsed, raw }`.

Enable by setting `LLM__API_KEY` (and `LLM__MODEL` / `LLM__BASE_URL` if using a non-OpenAI provider).

---

## Email integration (optional, gated)

Email sending lives in `src/worker_files/email_utils.py` and is disabled by default (`EMAIL__ENABLED=false`). Fill in the SMTP settings in `.env` and set `EMAIL__ENABLED=true` to start sending emails from the worker.

Common SMTP hosts/ports:
- Gmail: `smtp.gmail.com:587` (STARTTLS) or `:465` (SSL)
- Outlook/Office365: `smtp.office365.com:587`
- SendGrid: `smtp.sendgrid.net:587`
- AWS SES: `email-smtp.<region>.amazonaws.com:587`

---

## Troubleshooting

- API returns 200 with null body:
  - Ensure the route returns `JSONResponse(..., content=result)` in the success path.

- Redis connection refused:
  - Start Redis (brew, Docker) and verify `redis-cli ping` returns `PONG`.
  - Ensure `REDIS__URL` matches your Redis instance.

- macOS worker crash (fork safety):
  - Run with `OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES` or switch to a `SimpleWorker` in `src/worker/worker.py`.

- No background job enqueued:
  - Only fraud (`isFraud == 1`) enqueues by default. For testing, temporarily enqueue unconditionally.

- Not seeing LLM explanation:
  - The worker prints it to the console; ensure the worker is running.
  - You can also fetch the RQ job result by `alert_job_id`.

---

## Developer notes

- Keep API thin: prediction + enqueue. Heavy work runs in the worker.
- SHAP values are computed in the API, passed to the worker as a dict.
- LLM/email code is isolated in `src/worker_files/llm.py` and `src/worker_files/email_utils.py`.

---

<p><small>Project based on the <a target="_blank" href="https://github.com/Chim-SO/cookiecutter-mlops/">cookiecutter MLOps project template</a> and <a target="_blank" href="https://drivendata.github.io/cookiecutter-data-science/">cookiecutter data science</a>.</small></p>
