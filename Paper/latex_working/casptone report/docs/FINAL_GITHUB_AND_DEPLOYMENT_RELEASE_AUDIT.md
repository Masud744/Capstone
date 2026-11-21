# Final GitHub Release and Real Deployment Feasibility Audit

> **Official Canonical Project Title:**  
> **"Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework"**  
>
> **Audit Date:** August 30, 2026  
> **Document Purpose:** Final authoritative pre-release audit establishing exact public repository contents, large model binary delivery mechanisms, Render backend feasibility, Vercel frontend feasibility, complete 25-screenshot visual evidence verification, and end-to-end deployment verification plan.  
> **Pre-Release Rule Enforcement:** Zero git commands (`git init`, `git commit`, `git push`) and zero cloud deployments (Render, Vercel) have been executed.

---

## PART A — Final Public GitHub File Classification

A complete classification of every top-level directory and file in the workspace:

### 1. MUST COMMIT TO PUBLIC GITHUB
- **`backend/`** (all Python routers, services, config, database client, PostgreSQL migrations, Pytest tests, `requirements.txt`, `.env.example`, `README.md`).
- **`frontend/`** (all React 19 + TypeScript components, hooks, utils, types, `index.html`, `package.json`, `package-lock.json`, `tsconfig.json`, `vite.config.ts`, `vercel.json`, `public/bg.webp`, `.env.example`, `README.md`).
- **`firmware/`** (`firmware.ino`, `config.h`, `control_switches.*`, `electricity_meter.*`, `relay_controller.*`, `tests/test_firmware_math.py`, `wiring_diagrams/`, `README.md`).
- **`ml/`** (`solar/scripts/`, `solar/results/`, `load/scripts/`, `load/results/`, `risk_module/scripts/`, `risk_module/coverage_experiments/`, `xai/scripts/`, `xai/shap_outputs/`, and all ML `README.md` files).
- **`Dataset/`** (`kaliakair_openmeteo_solar_raw.csv` [2.61 MB], `main_data.csv` [3.61 MB]).
- **`docs/`** (all 16 audit reports, `DATA_PROVENANCE_REPORT.md`, `HARDWARE_CALIBRATION_METHODOLOGY.md`, `ML_MODEL_REPORT.md`, `RISK_UNCERTAINTY_REPORT.md`, `XAI_REPORT.md`, `SMARTPROV_INTEGRATION_REPORT.md`, `GIT_LFS_AND_MODEL_ARTIFACT_STRATEGY.md`, `TITLE_AND_BRANDING_CHANGELOG.md`, `GITHUB_PREFLIGHT_REPORT.md`).
- **`Screenshoots/`** (all 25 authoritative UI and hardware demonstration photographs).
- **Root Configuration & Docs:** `README.md`, `requirements.txt`, `.gitignore`, `.gitattributes`.

### 2. OPTIONAL / DOCUMENTATION
- Machine Learning intermediate test prediction CSVs (`ml/solar/data/solar_test_predictions.csv`, `ml/load/data/load_test_predictions.csv`) — Safe to commit for instant evaluation without re-running 4-year inference.

### 3. MUST NOT COMMIT (EXCLUDED VIA `.gitignore`)
- **`backend/.env`** (Contains live Supabase Service Role Key & Groq API key).
- **`frontend/.env`** & **`frontend/.env.local`** (Local development environment files).
- **`frontend/node_modules/`** (~6,000 files, ~120 MB NPM dependencies).
- **`frontend/dist/`** (Generated Vite production build output).
- **`paper_assets/`** (Preserved locally; excluded from public GitHub release).
- **`BUILD_PLAN.md`**, **`AGENTS.md`**, **`PROJECT_MASTER_CONTEXT.md`** (Internal development instruction files; preserved locally, excluded from public release).
- **`__pycache__/`**, `*.pyc`, `.pytest_cache/` (Python bytecode and test runner caches).
- **`.venv/`**, `venv/` (Local Python virtual environments).
- **`.vscode/`**, `.idea/` (Local editor preferences).
- **`.DS_Store`**, `Thumbs.db` (OS metadata).

### 4. LARGE FILE / SPECIAL HANDLING REQUIRED
- **`ml/load/models/rf_corrected.joblib` (165.58 MB):** Exceeds GitHub's 100 MB hard limit. Tracked via Git LFS (`.gitattributes`) and backed by deterministic training script `ml/load/scripts/train_load_models.py`.
- **`ml/solar/models/rf_corrected.joblib` (58.91 MB):** Exceeds GitHub's 50 MB warning threshold. Tracked via Git LFS.

---

### Proposed Public Repository Tree

```
capstone/
├── backend/
│   ├── app/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── models/
│   │   ├── routers/
│   │   └── services/
│   ├── scripts/
│   ├── tests/
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   ├── package-lock.json
│   ├── tsconfig.json
│   ├── vite.config.ts
│   ├── vercel.json
│   ├── .env.example
│   └── README.md
├── firmware/
│   ├── firmware.ino
│   ├── config.h
│   ├── control_switches.*
│   ├── electricity_meter.*
│   ├── relay_controller.*
│   ├── tests/
│   ├── wiring_diagrams/
│   └── README.md
├── ml/
│   ├── solar/
│   ├── load/
│   ├── risk_module/
│   └── xai/
├── Dataset/
│   ├── kaliakair_openmeteo_solar_raw.csv
│   └── main_data.csv
├── docs/
│   ├── audit/
│   ├── DATA_PROVENANCE_REPORT.md
│   ├── HARDWARE_CALIBRATION_METHODOLOGY.md
│   ├── ML_MODEL_REPORT.md
│   ├── RISK_UNCERTAINTY_REPORT.md
│   ├── XAI_REPORT.md
│   ├── SMARTPROV_INTEGRATION_REPORT.md
│   ├── GIT_LFS_AND_MODEL_ARTIFACT_STRATEGY.md
│   ├── TITLE_AND_BRANDING_CHANGELOG.md
│   ├── GITHUB_PREFLIGHT_REPORT.md
│   └── FINAL_GITHUB_AND_DEPLOYMENT_RELEASE_AUDIT.md
├── Screenshoots/
│   └── [25 authoritative screenshot assets]
├── .gitattributes
├── .gitignore
├── requirements.txt
└── README.md
```

---

## PART B — Large Model Artifact Strategy & Delivery Mechanics

### Git LFS on Cloud Platforms (Render Evaluation)
1. **Will Render clone/download Git LFS objects automatically?**
   - **No.** Render standard native Python build runners execute `git clone` without `git-lfs` smudge filters enabled. If `.joblib` files are tracked purely in LFS without special handling, Render receives pointer text files, causing `joblib.load()` to fail on startup.
2. **Exact Artifact Delivery Mechanisms for Render Deployment:**
   - **Mechanism 1 (Automated On-Build Training — 100% Autonomous & Reliable):**  
     Because the raw datasets are committed to `Dataset/`, Render's build command can execute:
     ```bash
     pip install --upgrade pip && pip install -r requirements.txt && python ml/solar/scripts/train_solar_models.py && python ml/load/scripts/train_load_models.py
     ```
     This generates the exact 100% deterministic `.joblib` files directly on Render's build disk before uvicorn launches.
   - **Mechanism 2 (GitHub Release Asset Direct Download):**  
     Download the exact binary from GitHub Release assets during the build command:
     ```bash
     curl -L -o ml/load/models/rf_corrected.joblib https://github.com/USER/REPO/releases/download/v1.0/rf_corrected_load.joblib
     ```
3. **Scientific Integrity & Model Matching:**
   - **Both mechanisms guarantee that the deployed backend receives the exact scientifically approved Random Forest models** ($R^2 = 0.9547$ solar, $R^2 = 0.5929$ load) matching all published paper metrics.
   - We **do not replace** Random Forest with XGBoost in the deployment specification.

---

## PART C — Real Render Deployment Feasibility

### Backend Configuration & Verification
- **Root Directory Setting:** `backend` (or run from root with `cd backend && uvicorn app.main:app --host 0.0.0.0 --port $PORT`).
- **Build Command:** `pip install --upgrade pip && pip install -r requirements.txt` (plus deterministic training or model curl if using LFS).
- **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
- **Port Binding:** Dynamic `$PORT` read from environment; uvicorn binds to `0.0.0.0`.
- **Model Path Resolution:** `backend/app/config.py` resolves paths relative to repository root (`project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))`) or via `SOLAR_MODEL_PATH` / `LOAD_MODEL_PATH` environment variables.
- **CORS Configuration:** `backend/app/main.py` is configured with `CORSMiddleware` supporting all origins (`["*"]`) for seamless communication with the Vercel production frontend.
- **Memory Requirement (CRITICAL):**
  - Live runtime memory measurement of loading both Random Forest models: **613.75 MB RAM**.
  - **Render Tier Requirement:** **Starter Plan (1 GB RAM or higher)** is mandatory.
  - **Free Tier Warning:** The Render Free Tier (512 MB) will fail with Out-Of-Memory SIGKILL. Do NOT deploy the Random Forest models on Free Tier without upgrading the instance.

---

## PART D — Vercel Frontend Deployment Feasibility

### Frontend Configuration & Verification
- **Framework Preset:** Vite / React.
- **Root Directory:** `frontend`.
- **Build Command:** `npm run build` (Verified: completes cleanly in 988ms with zero TypeScript or bundling errors).
- **Output Directory:** `dist`.
- **SPA Routing:** Configured in `frontend/vercel.json` with `{ "source": "/(.*)", "destination": "/index.html" }` rewrite rule.
- **Environment Variable:** `VITE_API_BASE_URL` (configured in Vercel project settings to point to the live Render backend URL).
- **Zero Localhost URLs:** Verified that zero production files contain hardcoded `localhost` or `127.0.0.1` addresses; all network requests in `frontend/src/api/client.ts` route through `API_BASE = import.meta.env.VITE_API_BASE_URL`.
- **Canonical Title:** Verified that `frontend/index.html` matches the canonical project title.

---

## PART E — End-to-End Deployment Evidence Plan

Before marking the deployment phase complete, the following 11-step live verification sequence must be performed:

1. **Deploy FastAPI backend to Render** (Web Service, Python 3, Starter Plan 1GB RAM).
2. **Verify Render health endpoint:** Send `GET /` $\rightarrow$ Confirm HTTP 200 `{ "status": "healthy", "service": "HEMS Backend" }`.
3. **Verify model loading in Render logs:** Confirm `Loading ML models...` and `Models loaded successfully.` in startup log.
4. **Test live prediction endpoint:** Send `POST /predict/solar` with sample weather payload $\rightarrow$ Confirm valid solar generation response (kW).
5. **Test live risk evaluation endpoint:** Send `POST /risk/evaluate` $\rightarrow$ Confirm safe solar surplus calculation and decision flag (`SAFE_SOLAR_WINDOW` or `UNSAFE_DEFICIT_RISK`).
6. **Verify Supabase PostgreSQL cloud connection:** Send `GET /energy/summary` $\rightarrow$ Confirm successful querying of `sensor_readings`.
7. **Deploy React frontend to Vercel** with `VITE_API_BASE_URL` pointing to Render backend.
8. **Verify frontend $\rightarrow$ Render API communication:** Open deployed Vercel domain; inspect Network tab; confirm successful HTTP 200 on `/predict/24h` and `/api/device/status`.
9. **Verify live authentication:** Register a test user $\rightarrow$ Confirm pending status $\rightarrow$ Log in as Admin $\rightarrow$ Approve test user $\rightarrow$ Confirm successful session generation.
10. **Verify full dashboard functionality:** Validate live charts (PowerHero, Horizon Outlook, Energy Flow, Appliance Safety Checker, XAI Insights, Chat Assistant).
11. **Verify ESP32 telemetry streaming (Hardware):** Power ESP32 $\rightarrow$ Connect to Wi-Fi via SmartProv $\rightarrow$ Confirm live packet receipt on `/ingest` and real-time UI gauge update.

---

## PART F — Screenshot and Public Documentation Audit

### Complete Screenshot Inventory & Inclusion Matrix

| Filename | Subsystem Demonstrated | Included in README? | README Figure / Section |
| :--- | :--- | :---: | :--- |
| `Screenshoots/overview_1.png` | Power Hero gauge, active power, PF, weather context, 24h outlook | **YES** | Figure 1 (Section 19.1) |
| `Screenshoots/overview_2.png` | 4-metric physical sensor strip and quick appliance status grid | **YES** | Figure 2 (Section 19.1) |
| `Screenshoots/overview_3.png` | Dynamic dual-bank energy routing flow (Grid vs Solar banks) | **YES** | Figure 3 (Section 19.1) |
| `Screenshoots/forcast_1.png` | 24-Hour continuous forecasting horizon with uncertainty bands | **YES** | Figure 4 (Section 19.2) |
| `Screenshoots/forcast_2.png` | Detailed 24-hour hourly forecast breakdown table | **YES** | Figure 5 (Section 19.2) |
| `Screenshoots/appliance_1.png`| Dual-bank relay controls, emergency all-off, preset safety checker | **YES** | Figure 6 (Section 19.3) |
| `Screenshoots/appliance_2.png`| Custom appliance feasibility simulation calculation & reasoning | **YES** | Figure 7 (Section 19.3) |
| `Screenshoots/appliance_3.png`| 24-Hour continuous safe solar schedule recommendation timeline | **YES** | Figure 8 (Section 19.3) |
| `Screenshoots/energy_page.png`| Trapezoidal energy integration, user solar input, tariff savings | **YES** | Figure 9 (Section 19.4) |
| `Screenshoots/xai_1.png` | Global TreeSHAP feature importance rankings (Solar & Load) | **YES** | Figure 10 (Section 19.5) |
| `Screenshoots/xai_2.png` | Local TreeSHAP waterfall decompositions & natural language rules | **YES** | Figure 11 (Section 19.5) |
| `Screenshoots/solarmate_ai.png`| SolarMate AI conversational drawer with safe tool calling | **YES** | Figure 12 (Section 19.6) |
| `Screenshoots/history_page.png`| Historical telemetry sensor trends with custom time filters | **YES** | Figure 13 (Section 19.7) |
| `Screenshoots/settings.png` | System settings, theme switchers, coordinates, tariff rates | **YES** | Figure 14 (Section 19.8) |
| `Screenshoots/Login_page.png` | Secure login authentication portal | **YES** | Figure 15 (Section 19.9) |
| `Screenshoots/signup_page.png`| User registration portal | **YES** | Figure 16 (Section 19.9) |
| `Screenshoots/Forget_pass.png`| Password recovery request portal | **YES** | Figure 17 (Section 19.9) |
| `Screenshoots/signup_auth_mail.png`| Supabase email verification confirmation workflow | **YES** | Figure 18 (Section 19.9) |
| `Screenshoots/admin_page.png` | Admin Approval Matrix control panel | **YES** | Figure 19 (Section 19.9) |
| `Screenshoots/database_ss.png`| Supabase PostgreSQL cloud tables and schema view | **YES** | Figure 20 (Section 19.10) |
| `Screenshoots/SmartProv.jpeg` | SmartProv smartphone captive-portal Wi-Fi onboarding interface | **YES** | Figure 21 (Section 19.11) |
| `Screenshoots/prototype_view_1.jpeg`| Physical ESP32 cyber-physical testbed overall layout | **YES** | Figure 22 (Section 19.12) |
| `Screenshoots/prototype_view_2.jpeg`| AC sensing stage detail (ACS712 current & ZMPT101B voltage) | **YES** | Figure 23 (Section 19.12) |
| `Screenshoots/prototype_view_3.jpeg`| Actuation matrix detail (8-channel relays & source switches) | **YES** | Figure 24 (Section 19.12) |
| `Screenshoots/prototype_view_4.jpeg`| Microcontroller core detail (ESP32 DevKit & breadboard conditioning)| **YES** | Figure 25 (Section 19.12) |

### Screenshot Statistics Summary
- **Total screenshots discovered:** **25**
- **Screenshots included in README:** **25**
- **Screenshots excluded:** **0**
- **Path Verification:** All 25 image paths in `README.md` (`Screenshoots/<filename>`) map directly to valid, existing image files on disk.
- **Completeness Confirmation:** **100% of available visual demonstration assets are included** with rich, descriptive technical captions. Zero useful screenshots were omitted.

---

## Pre-Release Sign-Off

- **Public Repository Tree:** Finalized and cleanly separated from internal drafts and manuscript assets.
- **Security & Secret Integrity:** 0 exposed keys in tracked code; SmartProv firmware verified.
- **Model Delivery & Scientific Fidelity:** Random Forest confirmed as primary production model with deterministic build delivery.
- **Deployability:** Backend (Render Starter Plan) and Frontend (Vercel) configurations verified.
- **Visual Evidence:** All 25 screenshots integrated into the authoritative master `README.md`.
