# SentinelRisk

[Open the live demo](https://sentinel-risk.vercel.app/) · [Explore the API](https://sentinelrisk.onrender.com/docs) · [Run locally](#run-locally) · [See validation results](#model-evaluation)

SentinelRisk scores simulated financial transactions and decides whether to allow them, request a one-time password (OTP), or block them. It combines an XGBoost model with decision rules and shows how those decisions change over time.

The demo uses synthetic PaySim data and moves no money. Use fictional balances and a test inbox you control.

## Try the same amount three ways

Open **New Transaction** in the [demo](https://sentinel-risk.vercel.app/). Enter the same amount and balances each time, changing only the transaction type. These examples were verified locally with the included v1 model.

| Transaction type | Amount | Sender old → new | Receiver old → new | Expected decision |
| --- | ---: | ---: | ---: | --- |
| `PAYMENT` | 100 | 1000 → 900 | 0 → 100 | `ALLOW` |
| `CASH_OUT` | 100 | 1000 → 900 | 0 → 100 | `OTP_REQUIRED` |
| `TRANSFER` | 100 | 1000 → 900 | 0 → 100 | `BLOCK` |

For the cash-out example, enter a test email address before submitting. The code expires after five minutes. Email delivery depends on the server's SMTP configuration.

Return to **Dashboard** to see the counts and daily trend. The dashboard counts each original decision, so a verified challenge still appears under **OTP Required**. The public demo shares these totals across visitors.

## How a decision is made

```mermaid
flowchart LR
    UI["React dashboard and form<br/>Vercel"] <-->|HTTPS| API["FastAPI<br/>Render"]
    API --> F["Feature engineering"]
    F --> M["XGBoost v1"]
    M --> R["Risk thresholds and rules"]
    R --> API
    API <-->|SQLAlchemy| DB[("PostgreSQL<br/>Supabase")]
    API -->|OTP challenge| Mail["SMTP email"]
```

1. **Build six features.** The [feature code](Backend/feature_store/feature_logic.py) computes the log of the amount, two transaction-type flags, the changes in sender and receiver balances, and a numeric transaction-type code.
2. **Score the transaction.** The [inference code](Backend/ml/inference.py) looks up the active model in PostgreSQL and loads the model file from the backend. Rules can raise the score for some cash-outs and transfers. The API field `fraud_probability` contains this adjusted score.
3. **Choose an action.** The [prediction route](Backend/api/routes/predict.py) blocks a transaction when the adjusted score is at least 0.015. Otherwise, it requests an OTP for scores of at least 0.005. It allows lower scores, including those labeled `MONITOR` or `REVIEW`.
4. **Record the decision.** FastAPI saves the transaction ID, score, decision, model version, and timestamp. The React dashboard uses Recharts to plot daily decision counts. A blocked transaction may still be legitimate.

## Model evaluation

The local PaySim feature file contained **200,000 transactions**, including **52 labeled fraud cases**. The [training script](Backend/ml/train.py) compares logistic regression with XGBoost using a stratified 80/20 split and a random seed of 42.

Re-evaluating the bundled XGBoost model on the reconstructed validation split gave the following results.

| Measure | Result |
| --- | ---: |
| Validation transactions | 40,000 |
| Labeled fraud cases | 10 |
| ROC-AUC on raw model scores | 0.8814 |
| Average precision on raw model scores | 0.4147 |

The decision rules produce a different view of performance. Of the 10 fraud cases, the system blocked 5, challenged 1, and allowed 4. It also blocked 56 and challenged 193 of the 39,990 legitimate transactions.

**These results are preliminary.** With only 10 positive examples, a single case changes the share of fraud blocked by 10 percentage points. The [saved metrics file](Backend/model_registry/xgboost/metrics.json) reports a ROC-AUC of 1.0, which this evaluation did not reproduce. The original feature CSV is excluded from Git. An independent test set is still needed.

The demo also uses post-transaction balances. A system that scores payments before authorization would need to verify which balances are available at decision time.

## Run locally

Use Python 3.10 and Node.js 22.12+ with npm. The commands below use PowerShell in a fresh checkout. The bundled model lets you run the demo without downloading the training data or connecting to Supabase.

### 1. Start the API

From the repository root, create a virtual environment and a local SQLite database. The database lives inside the ignored `venv` folder and is removed if you delete that folder.

```powershell
Set-Location Backend
py -3.10 -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
$env:DATABASE_URL = "sqlite:///venv/sentinelrisk.db"
$env:FRONTEND_ORIGINS = "http://localhost:5173"
.\venv\Scripts\python.exe -m scripts.init_db
.\venv\Scripts\python.exe -m scripts.register_model
.\venv\Scripts\python.exe -m uvicorn api.main:app --reload
```

Run `scripts.register_model` only once per fresh database. On subsequent starts, set the two environment variables in the backend terminal and run the Uvicorn command from `Backend`. Open [local API docs](http://localhost:8000/docs) to try the endpoints.

### 2. Start the frontend

In a second PowerShell terminal, start from the repository root.

```powershell
Set-Location frontend
npm ci
$env:VITE_API_BASE_URL = "http://localhost:8000"
npm run dev
```

Open [localhost:5173](http://localhost:5173). Try the payment and transfer examples first. Neither requires email delivery.

### 3. Configure optional email delivery

Set `SMTP_HOST`, `SMTP_PORT` (default 587), `SMTP_USER`, `SMTP_PASS`, and `FROM_EMAIL` in `Backend/.env` and restart the API. Use a test mailbox. The demo currently logs OTP values during development and stores them in the database, so use synthetic transactions only.

## API reference

| Method | Endpoint | Purpose |
| --- | --- | --- |
| POST | `/predict` | Score a transaction, record its decision, and start a challenge when required |
| POST | `/otp/verify` | Verify a code using `transaction_id` and `otp_code` |
| GET | `/dashboard/metrics` | Count total, allowed, challenged, and blocked transactions |
| GET | `/dashboard/trend` | Group decisions by day |

## Deployment

| Service | Responsibility | Configuration |
| --- | --- | --- |
| Vercel | React and Vite frontend | `VITE_API_BASE_URL` points to the public FastAPI URL |
| Render | FastAPI, model inference, and email delivery | `DATABASE_URL`, `FRONTEND_ORIGINS`, and SMTP settings |
| Supabase | PostgreSQL database | Model registry, prediction history, and OTP challenges |

Keep the database connection string and SMTP credentials on the backend. Vite exposes variables prefixed with `VITE_` to the browser.

## Next steps

- Evaluate a second model on a larger PaySim sample with a separate time-based test set.
- Compare thresholds by tracking missed fraud, legitimate transactions blocked, and OTP challenges.
- Remove sensitive debug logs and protect OTP storage before using real customer data.
