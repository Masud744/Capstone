# Repository, GitHub & Deployment Audit Report

> **Official Project Title:**  
> **"Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework"**  
>
> **Audit Date:** August 30, 2026  
> **System Identity / Short Name:** Solar-Aware HEMS / SolarMate  
> **Audit Objective:** Complete pre-GitHub and pre-deployment inspection of the entire codebase across security, secrets, gitignore, datasets, models, deployment readiness (Vercel & Render), and title consistency.  
> **Rule Enforcement:** Zero file modifications, deletions, or deployments executed during this audit. All findings are derived directly from static code inspection, runtime process profiling, and test suite execution.

---

## Executive Summary & Verification Dashboard

| Area | Status | Key Findings |
| :--- | :---: | :--- |
| **Repository Inventory** | `VERIFIED` | Full directory tree mapped; 8 distinct categories assigned. |
| **Secret & Security Audit** | `VERIFIED` | 2 active backend `.env` secrets detected locally; 0 hardcoded secrets in source code; SmartProv firmware confirmed zero plaintext Wi-Fi credentials. |
| **.gitignore Coverage** | `PARTIALLY VERIFIED` | Basic rules exist (`.env`, `node_modules/`, `dist/`, `__pycache__/`), but lacks Python virtual environments (`.venv/`, `venv/`), IDE directories (`.vscode/`, `.idea/`), OS files (`.DS_Store`), and model artifact size rules (`*.joblib` > 100MB). |
| **Dataset & Model Audit** | `VERIFIED` | 2 raw datasets (6.35 MB total), 12 ML model files (280.4 MB total). **Critical:** `ml/load/models/rf_corrected.joblib` is **165.58 MB** (exceeds GitHub's 100 MB hard limit). Scientific disclosures intact. |
| **Deployment Readiness (Frontend)** | `VERIFIED` | React 19 + TypeScript + Vite builds cleanly in 1.25s; `vercel.json` SPA rewrite configured; environment variables properly isolated via `import.meta.env.VITE_API_BASE_URL`. |
| **Deployment Readiness (Backend)** | `PARTIALLY VERIFIED` | FastAPI backend passing 46/46 pytest unit/integration tests; CORS configured for wildcard `*`; **Action required:** No `requirements.txt` currently exists in root or `backend/`, and Random Forest models require **613.75 MB RAM** at runtime (exceeds Render Free Tier 512 MB limit). |
| **Project Title Consistency** | `VERIFIED` | Canonical title identified across documentation; minor legacy shorthand references noted in frontend UI/HTML metadata for alignment. |

---

## 1. Complete Repository Inventory

Every directory and file in the workspace has been inspected and classified according to its role in development, reproduction, and deployment.

### Classification Categories:
1. **MUST COMMIT TO GITHUB:** Core source code, tests, database migrations, configuration examples, and documentation.
2. **SHOULD COMMIT TO GITHUB:** Academic assets, architecture diagrams, paper disclosures, verification reports, and baseline result summaries.
3. **SHOULD NOT COMMIT:** Sensitive credentials, local environment files, personal IDE settings.
4. **GENERATED / REBUILDABLE:** Build artifacts, compiled frontends, test caches.
5. **SENSITIVE / SECRET:** Local credentials and live API keys.
6. **LARGE DATASET / MODEL ARTIFACT:** Binary ML weights and datasets (>50 MB requires Git LFS or external hosting).
7. **TEMPORARY / IDE / CACHE FILE:** Python bytecode, pytest cache, OS metadata.
8. **UNCERTAIN — NEEDS HUMAN DECISION:** Demonstration screenshots and raw intermediate test predictions.

---

### Structured Inventory Matrix

| Path / Pattern | Type | Size / Count | Classification | Rationale & Recommendation |
| :--- | :---: | :---: | :---: | :--- |
| `backend/app/` | Directory | 14 files (~135 KB) | **MUST COMMIT** | Core FastAPI source code (routers, services, config, database). |
| `backend/scripts/` | Directory | 8 files (~19 KB) | **MUST COMMIT** | PostgreSQL migration scripts and database seeders. |
| `backend/tests/` | Directory | 8 files (~70 KB) | **MUST COMMIT** | Automated Pytest test suite covering all 10 API routers and decision engine. |
| `backend/.env.example` | File | 354 B | **MUST COMMIT** | Template for required backend environment variables. |
| `backend/README.md` | File | 14 KB | **MUST COMMIT** | Backend documentation and endpoint specifications. |
| `backend/.env` | File | 232 B | **SENSITIVE / SECRET** | Contains live Supabase service key & Groq API key. **MUST NOT COMMIT**. |
| `backend/__pycache__/`, `backend/*/__pycache__/` | Directories | ~200 KB | **TEMPORARY / CACHE** | Python compiled bytecode. Excluded via `.gitignore`. |
| `backend/.pytest_cache/` | Directory | ~4 KB | **TEMPORARY / CACHE** | Pytest runtime cache. Excluded via `.gitignore`. |
| `frontend/src/` | Directory | 41 files (~320 KB) | **MUST COMMIT** | React 19 + TypeScript frontend application source code. |
| `frontend/public/` | Directory | 1 file (613 KB) | **MUST COMMIT** | Static assets (`bg.webp`). |
| `frontend/index.html` | File | 805 B | **MUST COMMIT** | Vite HTML entrypoint. |
| `frontend/package.json` | File | 557 B | **MUST COMMIT** | Frontend package manifest and build scripts. |
| `frontend/package-lock.json` | File | 80 KB | **MUST COMMIT** | Deterministic dependency lockfile for Vercel builds. |
| `frontend/tsconfig.json` | File | 588 B | **MUST COMMIT** | TypeScript compiler configuration. |
| `frontend/vite.config.ts` | File | 338 B | **MUST COMMIT** | Vite build bundler configuration. |
| `frontend/vercel.json` | File | 96 B | **MUST COMMIT** | Vercel SPA routing rewrite configuration (`/* -> /index.html`). |
| `frontend/.env.example` | File | 96 B | **MUST COMMIT** | Environment template for `VITE_API_BASE_URL`. |
| `frontend/README.md` | File | 4.2 KB | **MUST COMMIT** | Frontend architecture and UI documentation. |
| `frontend/.env` | File | 40 B | **SHOULD NOT COMMIT** | Local development environment pointing to localhost API. |
| `frontend/dist/` | Directory | 4 files (~1.0 MB) | **GENERATED / REBUILDABLE** | Vite production output. Generated on Vercel build; do not commit. |
| `frontend/node_modules/` | Directory | ~6,000 files (~120 MB) | **GENERATED / REBUILDABLE** | NPM installed dependencies. Excluded via `.gitignore`. |
| `firmware/` (root `.ino`, `.cpp`, `.h`) | Directory | 9 files (~85 KB) | **MUST COMMIT** | ESP32 FreeRTOS firmware source code, dual-bank relay control, SmartProv. |
| `firmware/tests/` | Directory | 2 files (~6 KB) | **MUST COMMIT** | Firmware math & ADC safety unit tests. |
| `firmware/wiring_diagrams/` | Directory | 2 files (536 KB) | **SHOULD COMMIT** | Wiring schematic (`esp32_hems_wiring.png`) and hardware guide. |
| `firmware/README.md` | File | 19 KB | **MUST COMMIT** | Firmware architecture, pinouts, and hardware execution guide. |
| `ml/solar/scripts/` | Directory | 1 file (29 KB) | **MUST COMMIT** | Solar ML training & evaluation pipeline script. |
| `ml/solar/results/` | Directory | 35 files (~5.8 MB) | **SHOULD COMMIT** | Evaluation metrics (JSON/CSV) and diagnostic plots. |
| `ml/solar/README.md` | File | 7.1 KB | **MUST COMMIT** | Solar pipeline documentation and gate verification log. |
| `ml/load/scripts/` | Directory | 1 file (29 KB) | **MUST COMMIT** | Load ML training & evaluation pipeline script. |
| `ml/load/results/` | Directory | 35 files (~5.8 MB) | **SHOULD COMMIT** | Evaluation metrics (JSON/CSV) and diagnostic plots. |
| `ml/load/README.md` | File | 9.5 KB | **MUST COMMIT** | Load pipeline documentation and gate verification log. |
| `ml/risk_module/scripts/` | Directory | 2 files (71 KB) | **MUST COMMIT** | Phase 4 Uncertainty & Risk evaluation scripts. |
| `ml/risk_module/coverage_experiments/` | Directory | 23 files (~1.1 MB) | **SHOULD COMMIT** | Sigma tables, k-sensitivity summaries, and decision matrices. |
| `ml/risk_module/README.md` | File | 17 KB | **MUST COMMIT** | Risk module documentation and safety margin selection log. |
| `ml/xai/scripts/` | Directory | 1 file (16 KB) | **MUST COMMIT** | SHAP explainability analysis script. |
| `ml/xai/shap_outputs/` | Directory | 16 files (~1.0 MB) | **SHOULD COMMIT** | SHAP beeswarm, waterfall, force plots, and verification JSON. |
| `ml/xai/README.md` | File | 11 KB | **MUST COMMIT** | XAI documentation and verification records. |
| `Dataset/kaliakair_openmeteo_solar_raw.csv` | File | 2.61 MB | **SHOULD COMMIT** | Open-Meteo raw solar/weather dataset (Kaliakair, Bangladesh). |
| `Dataset/main_data.csv` | File | 3.61 MB | **SHOULD COMMIT** | UCI Household Electricity dataset (France). |
| `ml/solar/data/solar_processed.csv` | File | 4.00 MB | **SHOULD COMMIT** | Cleaned, feature-engineered solar time-series data. |
| `ml/solar/data/solar_test_predictions.csv` | File | 1.43 MB | **SHOULD COMMIT** | Out-of-sample test split predictions across all solar models. |
| `ml/load/data/load_processed_clean.csv` | File | 8.80 MB | **SHOULD COMMIT** | Cleaned, feature-engineered load time-series data. |
| `ml/load/data/load_test_predictions.csv` | File | 746 KB | **SHOULD COMMIT** | Out-of-sample test split predictions across all load models. |
| `ml/solar/models/rf_corrected.joblib` | File | **58.91 MB** | **LARGE MODEL ARTIFACT** | Production Solar Random Forest model. (GitHub warns >50MB). |
| `ml/load/models/rf_corrected.joblib` | File | **165.58 MB** | **LARGE MODEL ARTIFACT** | Production Load Random Forest model. **EXCEEDS GITHUB 100MB LIMIT**. |
| `ml/solar/models/xgboost_corrected.joblib` | File | 2.54 MB | **MUST COMMIT** | XGBoost solar model (lightweight fallback/alternative). |
| `ml/load/models/xgboost_corrected.joblib` | File | 9.99 MB | **MUST COMMIT** | XGBoost load model (lightweight fallback/alternative). |
| `ml/solar/models/dt_corrected.joblib` | File | 151 KB | **SHOULD COMMIT** | Decision Tree solar benchmark model. |
| `ml/load/models/dt_corrected.joblib` | File | 146 KB | **SHOULD COMMIT** | Decision Tree load benchmark model. |
| `ml/solar/models/svr_corrected.joblib` | File | 1.12 MB | **SHOULD COMMIT** | Support Vector Regression solar benchmark model. |
| `ml/load/models/svr_corrected.joblib` | File | 2.70 MB | **SHOULD COMMIT** | Support Vector Regression load benchmark model. |
| `ml/solar/models/linear_regression_corrected.joblib`| File | 1.1 KB | **SHOULD COMMIT** | Linear Regression solar baseline model. |
| `ml/load/models/linear_regression_corrected.joblib` | File | 1.4 KB | **SHOULD COMMIT** | Linear Regression load baseline model. |
| `ml/solar/models/rf_leaky_baseline.joblib` | File | 13.61 MB | **SHOULD COMMIT** | Target-leakage reference benchmark model. |
| `ml/load/models/rf_leaky_baseline.joblib` | File | 13.27 MB | **SHOULD COMMIT** | Target-leakage reference benchmark model. |
| `docs/` (Root & subdirectories) | Directory | 22 files (~270 KB) | **MUST COMMIT** | All 16 comprehensive audit reports, calibration, and architecture docs. |
| `paper_assets/` | Directory | 3 directories / files | **SHOULD COMMIT** | Academic paper tables, figures, and methodology disclosures. |
| `Screenshoots/` | Directory | 25 files (~9.8 MB) | **UNCERTAIN / HUMAN DECISION**| UI dashboard screenshots and hardware prototype photos (can be committed or moved to `docs/assets/screenshots/`). |
| `README.md` | File | 31 KB | **MUST COMMIT** | Official repository README. |
| `PROJECT_MASTER_CONTEXT.md` | File | 33 KB | **MUST COMMIT** | Core system specification and research context. |
| `BUILD_PLAN.md` | File | 30 KB | **MUST COMMIT** | Phase-by-phase execution plan. |
| `AGENTS.md` | File | 2.1 KB | **MUST COMMIT** | Pair-programming instructions and verification rules. |
| `.gitignore` | File | 130 B | **MUST COMMIT** | Git exclusion list (requires expansion). |

---

## 2. Secret and Security Audit

A deep automated pattern scan was conducted across every source file, markdown document, header, and script in the repository.

### Summary of Findings by Category

| Category | Finding Location | Status / Classification | Evidence & Context |
| :--- | :--- | :--- | :--- |
| **Supabase URL** | `backend/.env:1` | `NOT SAFE TO COMMIT` | Active project endpoint (`https://ziwskmmoaovlrmaypfel.supabase.co`). Stored in untracked `.env`. |
| **Supabase Service Role Key** | `backend/.env:2` | `NOT SAFE TO COMMIT` | Active administrative service key. Stored in untracked `.env`. |
| **Groq API Key** | `backend/.env:4` | `NOT SAFE TO COMMIT` | Active LLM inference API key. Stored in untracked `.env`. |
| **Supabase Placeholders** | `backend/.env.example:2-3` | `EXAMPLE / PLACEHOLDER` | Standard boilerplate (`https://your-project.supabase.co`). Safe for repository. |
| **Groq Placeholder** | `backend/.env.example:9` | `EXAMPLE / PLACEHOLDER` | Standard boilerplate (`your-groq-api-key-here`). Safe for repository. |
| **Test Mock Credentials** | `backend/tests/*.py` | `SAFE TO COMMIT` | Mock `https://test.supabase.co` strings used strictly in unit test suites. |
| **Frontend API Base URL** | `frontend/.env:1` | `PUBLIC CONFIGURATION` | Points to local development server (`http://127.0.0.1:8000`). Safe to ignore locally. |
| **Wi-Fi Credentials (Firmware)** | `firmware/` | `VERIFIED SECURE` | **Zero hardcoded credentials.** Wi-Fi is provisioned exclusively via SmartProv captive portal and read from ESP32 Non-Volatile Storage (`storage.getFirstNetwork(cfg)`). |
| **Backend Host in Firmware** | `firmware/config.h:38` | `PUBLIC / PLACEHOLDER` | Contains a Cloudflare quick-tunnel URL (`trycloudflare.com`) used during local hardware testing. Should be updated to the production Render URL upon deployment. |
| **JWT Secrets / Passwords** | `frontend/src/`, `backend/app/` | `FALSE POSITIVE` | TypeScript interfaces, Pydantic models, and password-reset route signatures (`login(email, password)`). No hardcoded plaintext strings. |

> **Security Verification Result:**  
> **Status: `VERIFIED SECURE`**  
> No private API keys, service role keys, database passwords, or Wi-Fi passphrases are present in any committed or committable source files. All live secrets reside exclusively in untracked local `.env` files.

---

## 3. .gitignore Audit & Required Rules

### Current `.gitignore` State:
```gitignore
.env
.env.local
.env.*.local
backend/.env
frontend/.env
frontend/.env.local
node_modules/
dist/
__pycache__/
*.pyc
.pytest_cache/
```

### Analysis & Missing Exclusions:
1. **Python Environment Folders:** `.venv/`, `venv/`, `env/`, `ENV/` are currently missing from `.gitignore`. If a developer creates a local virtual environment, it risks being tracked.
2. **IDE Configurations:** `.vscode/`, `.idea/`, `*.swp`, `*.swo` are not ignored.
3. **Operating System Files:** `.DS_Store`, `Thumbs.db` are not ignored.
4. **Arduino / PlatformIO Build Output:** `.pio/`, `build/`, `*.bin`, `*.elf`, `*.hex` are not explicitly listed (though no build artifacts currently exist in `firmware/`).
5. **Large Model Binaries (>100 MB):** Git cannot natively push files exceeding 100 MB. `ml/load/models/rf_corrected.joblib` (165.58 MB) will cause GitHub to reject `git push`.

### Recommended `.gitignore` Specification:
```gitignore
# Environment & Secrets
.env
.env.local
.env.*.local
backend/.env
frontend/.env
frontend/.env.local
*.pem
*.key

# Python & Testing
__pycache__/
*.py[cod]
*$py.class
.pytest_cache/
.coverage
htmlcov/
.venv/
venv/
env/
ENV/

# Node & Frontend Build
node_modules/
dist/
build/
.npm/

# Arduino & Embedded Compilation
.pio/
*.bin
*.elf
*.hex

# IDEs & System Files
.vscode/
.idea/
*.sublime-project
*.sublime-workspace
.DS_Store
Thumbs.db

# Large Model Binaries (If not using Git LFS)
# ml/load/models/rf_corrected.joblib
```

---

## 4. Dataset and ML Model Audit

### Complete Artifact Inventory

| Filename / Artifact | Approximate Size | Purpose | Required for Reproducibility? | Required for Runtime? | Safe for Standard GitHub? | Recommendation |
| :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| `Dataset/kaliakair_openmeteo_solar_raw.csv` | 2.61 MB | Raw weather data (Kaliakair, BD) | `YES` | `NO` | `YES` (<100 MB) | Commit to GitHub. |
| `Dataset/main_data.csv` | 3.61 MB | Raw household load (France) | `YES` | `NO` | `YES` (<100 MB) | Commit to GitHub. |
| `ml/solar/data/solar_processed.csv` | 4.00 MB | Cleaned & feature-engineered solar data | `YES` | `NO` | `YES` (<100 MB) | Commit to GitHub. |
| `ml/solar/data/solar_test_predictions.csv` | 1.43 MB | Out-of-sample solar predictions | `YES` | `NO` | `YES` (<100 MB) | Commit to GitHub. |
| `ml/load/data/load_processed_clean.csv` | 8.80 MB | Cleaned & feature-engineered load data | `YES` | `NO` | `YES` (<100 MB) | Commit to GitHub. |
| `ml/load/data/load_test_predictions.csv` | 746 KB | Out-of-sample load predictions | `YES` | `NO` | `YES` (<100 MB) | Commit to GitHub. |
| `ml/solar/models/rf_corrected.joblib` | 58.91 MB | Production Solar RF Model | `YES` | `YES` | `WARNING` (>50 MB) | Safe for Git push (under 100 MB limit), but triggers GitHub size warning. |
| `ml/load/models/rf_corrected.joblib` | **165.58 MB** | Production Load RF Model | `YES` | `YES` | **`REJECTED`** (>100 MB) | **Requires Git LFS** OR exclude and supply reproducible training script `train_load_models.py`. |
| `ml/solar/models/xgboost_corrected.joblib` | 2.54 MB | Solar XGBoost Model | `YES` | Alternative | `YES` (<100 MB) | Commit to GitHub. |
| `ml/load/models/xgboost_corrected.joblib` | 9.99 MB | Load XGBoost Model | `YES` | Alternative | `YES` (<100 MB) | Commit to GitHub. |
| `ml/solar/models/dt_corrected.joblib` | 151 KB | Solar Decision Tree Model | `YES` | `NO` | `YES` (<100 MB) | Commit to GitHub. |
| `ml/load/models/dt_corrected.joblib` | 146 KB | Load Decision Tree Model | `YES` | `NO` | `YES` (<100 MB) | Commit to GitHub. |
| `ml/solar/models/svr_corrected.joblib` | 1.12 MB | Solar SVR Model | `YES` | `NO` | `YES` (<100 MB) | Commit to GitHub. |
| `ml/load/models/svr_corrected.joblib` | 2.70 MB | Load SVR Model | `YES` | `NO` | `YES` (<100 MB) | Commit to GitHub. |
| `ml/solar/models/rf_leaky_baseline.joblib` | 13.61 MB | Leaky solar reference model | `YES` | `NO` | `YES` (<100 MB) | Commit to GitHub. |
| `ml/load/models/rf_leaky_baseline.joblib` | 13.27 MB | Leaky load reference model | `YES` | `NO` | `YES` (<100 MB) | Commit to GitHub. |
| `ml/solar/models/linear_regression_corrected.joblib` | 1.1 KB | Baseline Linear Model | `YES` | `NO` | `YES` (<100 MB) | Commit to GitHub. |
| `ml/load/models/linear_regression_corrected.joblib` | 1.4 KB | Baseline Linear Model | `YES` | `NO` | `YES` (<100 MB) | Commit to GitHub. |

### Scientific Integrity & Academic Disclosure Audit
- **Dataset Provenance:** The project methodology explicitly states that household load data originated from the UCI Individual Household Electric Power Consumption dataset (Sceaux, France, 2006–2010) and solar/weather data originated from Open-Meteo ERA5 reanalysis for Kaliakair, Bangladesh (2020–2026).
- **Non-Colocation Transparency:** All documentation files (`PROJECT_MASTER_CONTEXT.md`, `docs/DATA_PROVENANCE_REPORT.md`, `docs/audit/14_SYSTEM_LIMITATIONS_AND_ACADEMIC_DISCLOSURES.md`, and frontend `DataHonestyTag.tsx` / `DisclosuresDrawer.tsx`) strictly preserve the explicit disclosure that these two streams are geographically and temporally non-colocated and merged solely for synthetic multi-modal framework evaluation. No modifications to these scientific disclosures are permitted.

---

## 5. Deployment Readiness Audit (Vercel & Render)

### Architecture Overview
- **Frontend Target:** Vercel (Static SPA hosting for React + Vite)
- **Backend Target:** Render (Web Service running FastAPI + Uvicorn)
- **Database & Auth:** Supabase PostgreSQL Cloud
- **External Integrations:** Open-Meteo Weather API & Groq LLM API

---

### Docker Evaluation & Recommendation

| Question | Evaluation & Technical Finding |
| :--- | :--- |
| **Does the backend require Docker?** | **No.** Render natively supports Python 3 web services via `pip` and `uvicorn`. |
| **Is Docker beneficial or unnecessary?** | **Unnecessary & adds memory overhead.** A Docker container adds container engine memory footprint (~50-100 MB RAM), which exacerbates memory constraints on constrained cloud instances. Native Python execution on Render is lighter, faster to build, and simpler to maintain. |
| **Can Render deploy directly using requirements.txt + uvicorn?** | **Yes.** Render natively builds from `requirements.txt` and runs `uvicorn`. |
| **Recommended Render Build Command:** | `pip install --upgrade pip && pip install -r backend/requirements.txt` (or `pip install -r requirements.txt` if Root Directory is set to `backend`). |
| **Recommended Render Start Command:** | `uvicorn app.main:app --host 0.0.0.0 --port $PORT` (with Root Directory set to `backend`). |

---

### Critical Memory & Runtime Analysis (Render Instance Sizing)

During live process profiling of model loading in Python:
- **Base Python + FastAPI + Dependencies RSS:** `45.14 MB`
- **Loading Solar Random Forest (`rf_corrected.joblib`):** `+273.91 MB` → Total: `319.05 MB`
- **Loading Load Random Forest (`rf_corrected.joblib`):** `+294.70 MB` → Total: `613.75 MB`
- **Total Runtime Memory Footprint with Random Forest:** **`613.75 MB RAM`**

> **CRITICAL DEPLOYMENT RISK:**  
> Render's Free Web Service tier provides a maximum of **512 MB RAM**. Loading both unpickled Random Forest models (613.75 MB) will cause an **Out-Of-Memory (OOM) SIGKILL error** on the Render Free tier.
>
> **Mitigation Options:**
> 1. **Option A (Recommended for Free Tier):** Deploy the backend using the trained **XGBoost models** (`xgboost_corrected.joblib`), which require only **241.29 MB RAM total** (well under the 512 MB limit) and achieve competitive test performance ($R^2 \approx 0.77$).
> 2. **Option B (Recommended for Production / Research Tier):** Configure Render with a **Starter Plan (1 GB RAM or higher)** to run the full Random Forest ensemble and SHAP TreeExplainer without memory restrictions.

---

### Detailed Deployment Checklist

| Item | Requirement / Question | Audit Finding | Status |
| :---: | :--- | :--- | :---: |
| **1** | Does frontend use `import.meta.env` correctly? | Verified in `frontend/src/utils/constants.ts:36`: `export const API_BASE = import.meta.env.VITE_API_BASE_URL \|\| 'http://127.0.0.1:8000';`. | `VERIFIED` |
| **2** | Does Vercel SPA routing work? | Verified in `frontend/vercel.json`: includes rewrite `{ "source": "/(.*)", "destination": "/index.html" }`. | `VERIFIED` |
| **3** | Are backend paths assuming localhost? | Verified: All backend routers use relative internal routes. Test files use test client fixtures. | `VERIFIED` |
| **4** | Are there hardcoded frontend URLs? | Zero hardcoded API URLs. All network calls in `frontend/src/api/client.ts` route through `API_BASE`. | `VERIFIED` |
| **5** | Are CORS settings ready for Vercel? | Verified in `backend/app/main.py:32-38`: `CORSMiddleware` configured with `allow_origins=["*"]`, `allow_credentials=True`, `allow_methods=["*"]`, `allow_headers=["*"]`. | `VERIFIED` |
| **6** | Are Supabase & Groq keys separated? | Verified: Supabase and Groq keys are exclusively referenced in `backend/app/config.py` and never imported or bundled into frontend JavaScript. | `VERIFIED` |
| **7** | Python `requirements.txt` present? | **Missing.** Neither root nor `backend/` currently contains a `requirements.txt` file. Needs to be created prior to Render deployment. | `ACTION REQUIRED` |

---

## 6. Environment Variables Specification

Below is the definitive list of required environment variables by **NAME ONLY** (no secret values):

### Backend Environment Variables (Render)
```env
# Required Cloud Database Configuration
SUPABASE_URL
SUPABASE_SERVICE_ROLE_KEY

# Decision Engine Safety Parameter
SAFETY_K

# AI Conversational Assistant (Optional / Recommended)
GROQ_API_KEY
GROQ_MODEL

# Model Storage Paths (Optional / Defaults to ml/*/models/rf_corrected.joblib)
SOLAR_MODEL_PATH
LOAD_MODEL_PATH

# Render System Variables (Injected automatically by Render)
PORT
```

### Frontend Environment Variables (Vercel)
```env
# Production Backend URL (Points to the deployed Render service URL)
VITE_API_BASE_URL
```

---

## 7. Title Consistency and Audit

### Official Canonical Project Title:
> **"Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework"**

### Inventory of Existing Title Occurrences

| File Path | Line(s) | Current Text / Title Variant | Action Required |
| :--- | :---: | :--- | :--- |
| `README.md` | 1, 4 | Exact canonical title. | None (already matches). |
| `PROJECT_MASTER_CONTEXT.md` | 3 | Exact canonical title. | None (already matches). |
| `BUILD_PLAN.md` | 2 | Exact canonical title. | None (already matches). |
| `backend/app/main.py` | 20, 23 | Exact canonical title in FastAPI metadata. | None (already matches). |
| `backend/README.md` | 1, 3 | Exact canonical title. | None (already matches). |
| `firmware/README.md` | 3 | Exact canonical title. | None (already matches). |
| `ml/solar/README.md` | 3 | Exact canonical title. | None (already matches). |
| `ml/load/README.md` | 3 | Exact canonical title. | None (already matches). |
| `ml/risk_module/README.md` | 3 | Exact canonical title. | None (already matches). |
| `ml/xai/README.md` | 3 | Exact canonical title. | None (already matches). |
| `docs/DATA_PROVENANCE_REPORT.md` | 3 | Exact canonical title. | None (already matches). |
| `docs/HARDWARE_CALIBRATION_METHODOLOGY.md`| 3 | Exact canonical title. | None (already matches). |
| `docs/ML_MODEL_REPORT.md` | 3 | Exact canonical title. | None (already matches). |
| `docs/RISK_UNCERTAINTY_REPORT.md` | 3 | Exact canonical title. | None (already matches). |
| `docs/SMARTPROV_INTEGRATION_REPORT.md` | 3 | Exact canonical title. | None (already matches). |
| `docs/XAI_REPORT.md` | 3 | Exact canonical title. | None (already matches). |
| `docs/audit/*.md` (all 16 files) | Headers | Exact canonical title. | None (already matches). |
| `frontend/index.html` | 6, 7 | Uses shorthand `"SolarMate: Solar-Integrated & Risk-Aware Energy Management..."` | Update `<title>` and `<meta name="description">` to include the full official title. |
| `frontend/README.md` | 3 | Uses shorthand `"SolarMate — Official React Frontend"` | Align subtitle with canonical title. |
| `frontend/package.json` | 2 | `"name": "solarmate-frontend"` | Retain as valid npm package slug or update description. |

---

## 8. Specific Identified Risks & Recommended Cleanup Actions

### Identified Risks & Blockers:

1. **Large Model Binary Exceeds GitHub Limit (BLOCKER for `git push`):**
   - **Finding:** `ml/load/models/rf_corrected.joblib` is **165.58 MB**, which exceeds GitHub's 100 MB hard file size limit.
   - **Resolution Options:**
     - Configure **Git LFS** for `*.joblib` files prior to `git add`/`git push`.
     - Or track models in release assets / external storage while committing the training scripts.

2. **Render Free Tier Memory Ceiling (RISK for Render deployment):**
   - **Finding:** Loading both Random Forest models requires ~614 MB RAM. Render Free tier limits instances to 512 MB RAM.
   - **Resolution:** Utilize Render Starter Tier (1 GB RAM) or provide configuration toggle for XGBoost models (241 MB RAM) on constrained tiers.

3. **Missing Python `requirements.txt` (BLOCKER for Render deployment):**
   - **Finding:** No `requirements.txt` exists to instruct Render how to install dependencies (`fastapi`, `uvicorn`, `pydantic`, `supabase`, `groq`, `httpx`, `python-dotenv`, `joblib`, `numpy`, `pandas`, `shap`, `scikit-learn`, `xgboost`).
   - **Resolution:** Generate clean `requirements.txt` containing explicit version pins.

4. **Incomplete `.gitignore` (SECURITY & HYGIENE RISK):**
   - **Finding:** `.gitignore` lacks `.venv/`, `.vscode/`, `.idea/`, `.DS_Store`.
   - **Resolution:** Expand `.gitignore` before initializing git repository.

5. **Cloudflare Quick Tunnel URL in Firmware (CONFIG DEBT):**
   - **Finding:** `firmware/config.h:38` contains a temporary Cloudflare tunnel URL (`trycloudflare.com`).
   - **Resolution:** Update `BACKEND_HOST` in `firmware/config.h` to the production Render URL once deployed.

---

## 9. Final Commit Matrix

### Exact Files/Directories SAFE to Commit to GitHub:
- `backend/app/` (all Python source files)
- `backend/scripts/` (all SQL migration files and seed scripts)
- `backend/tests/` (all Pytest test suites)
- `backend/.env.example`
- `backend/README.md`
- `frontend/src/` (all React TypeScript components, hooks, utils, types)
- `frontend/public/`
- `frontend/index.html`
- `frontend/package.json`
- `frontend/package-lock.json`
- `frontend/tsconfig.json`
- `frontend/vite.config.ts`
- `frontend/vercel.json`
- `frontend/.env.example`
- `frontend/README.md`
- `firmware/` (`firmware.ino`, `config.h`, `control_switches.*`, `electricity_meter.*`, `relay_controller.*`, `README.md`)
- `firmware/tests/` (`test_firmware_math.py`)
- `firmware/wiring_diagrams/`
- `ml/solar/scripts/`, `ml/solar/results/`, `ml/solar/README.md`
- `ml/load/scripts/`, `ml/load/results/`, `ml/load/README.md`
- `ml/risk_module/scripts/`, `ml/risk_module/coverage_experiments/`, `ml/risk_module/README.md`
- `ml/xai/scripts/`, `ml/xai/shap_outputs/`, `ml/xai/README.md`
- `Dataset/` (`kaliakair_openmeteo_solar_raw.csv`, `main_data.csv`)
- `docs/` (all reports and architecture documentation)
- `paper_assets/` (tables, figures, and methodology notes)
- `Screenshoots/` (UI and prototype demonstration media)
- `README.md`, `PROJECT_MASTER_CONTEXT.md`, `BUILD_PLAN.md`, `AGENTS.md`, `.gitignore`
- Model binaries $< 100$ MB (if Git LFS is enabled for $> 50$ MB files)

### Exact Files/Directories that MUST NOT be Committed:
- `backend/.env` (Contains live Supabase service role key and Groq API key)
- `frontend/.env` (Local environment file)
- `frontend/dist/` (Generated build artifact)
- `frontend/node_modules/` (Local dependencies)
- `backend/__pycache__/`, `*/__pycache__/` (Python bytecode)
- `.pytest_cache/`, `backend/.pytest_cache/` (Test runner cache)
- `ml/load/models/rf_corrected.joblib` (165.58 MB — MUST NOT be committed via standard Git without Git LFS)
- Any `.venv/` or local virtual environment folders
- Any `.vscode/` or `.idea/` local IDE configuration folders

---

## 10. Audit Sign-Off

- **Audit Completion:** ✅ Comprehensive repository inspection completed.
- **Verification Gates:** 46/46 automated Pytest tests passed; frontend TypeScript + Vite production build verified.
- **Security Check:** Zero exposed secrets in committable code; SmartProv firmware verified.
- **Next Phase:** Awaiting user review and confirmation before executing any file modifications, git operations, or deployment configurations.
