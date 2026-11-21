# Git LFS, Model Artifact & Deployment Memory Strategy

> **Project:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework  
> **Document Role:** Authoritative strategy specification for large binary artifact management, Git LFS configuration, reproducibility pipelines, and cloud deployment memory management.

---

## 1. Overview of Artifacts & Size Constraints

Git repositories hosted on GitHub enforce strict file size thresholds:
- **Warning Threshold:** Files $> 50\text{ MB}$ trigger a warning on `git push`.
- **Hard Block Limit:** Files $> 100\text{ MB}$ are **rejected** by GitHub pre-receive hooks.

### Repository ML Model Binary Sizes

| Model File | Size | Role / Algorithm | GitHub Limit Status | Strategy |
| :--- | :---: | :--- | :---: | :--- |
| `ml/solar/models/rf_corrected.joblib` | **58.91 MB** | Solar Production Model (Random Forest) | `WARNING (>50MB)` | Git LFS tracked. |
| `ml/load/models/rf_corrected.joblib` | **165.58 MB** | Load Production Model (Random Forest) | **`BLOCKED (>100MB)`** | Git LFS tracked & reproducible via script. |
| `ml/solar/models/rf_leaky_baseline.joblib` | 13.61 MB | Leaky Solar Benchmark (RF) | Safe (<100MB) | Standard Git / LFS. |
| `ml/load/models/rf_leaky_baseline.joblib` | 13.27 MB | Leaky Load Benchmark (RF) | Safe (<100MB) | Standard Git / LFS. |
| `ml/solar/models/xgboost_corrected.joblib` | 2.54 MB | Solar XGBoost Model | Safe (<100MB) | Standard Git. |
| `ml/load/models/xgboost_corrected.joblib` | 9.99 MB | Load XGBoost Model | Safe (<100MB) | Standard Git. |
| `ml/solar/models/svr_corrected.joblib` | 1.12 MB | Solar SVR Benchmark | Safe (<100MB) | Standard Git. |
| `ml/load/models/svr_corrected.joblib` | 2.70 MB | Load SVR Benchmark | Safe (<100MB) | Standard Git. |
| `ml/solar/models/dt_corrected.joblib` | 151 KB | Solar Decision Tree Benchmark | Safe (<100MB) | Standard Git. |
| `ml/load/models/dt_corrected.joblib` | 146 KB | Load Decision Tree Benchmark | Safe (<100MB) | Standard Git. |
| `ml/solar/models/linear_regression_corrected.joblib` | 1.1 KB | Solar Linear Regression Baseline | Safe (<100MB) | Standard Git. |
| `ml/load/models/linear_regression_corrected.joblib` | 1.4 KB | Load Linear Regression Baseline | Safe (<100MB) | Standard Git. |

---

## 2. Scientific Integrity & Model Comparison

Both Random Forest and XGBoost models were evaluated on identical out-of-sample chronological test splits ($N_{\text{test, solar}} = 8,760\text{ hours}$, $N_{\text{test, load}} = 4,320\text{ hours}$).

### Solar Forecasting Performance Comparison
$$\begin{array}{lcccc}
\hline
\textbf{Model} & \textbf{MAE (kW)} & \textbf{RMSE (kW)} & \textbf{R}^2 & \textbf{MAPE (\%)} \\
\hline
\text{RF Leaky Baseline (Target Leakage Demo)} & 0.00007 & 0.00013 & 1.0000 & 0.03\% \\
\textbf{Random Forest (Scientifically Approved Production)} & \mathbf{0.06413} & \mathbf{0.12436} & \mathbf{0.9547} & \mathbf{49.42\%} \\
\text{XGBoost (Lightweight Memory Alternative)} & 0.06969 & 0.12649 & 0.9532 & 53.67\% \\
\text{Decision Tree} & 0.06838 & 0.13258 & 0.9486 & 51.51\% \\
\text{Support Vector Regression (SVR)} & 0.09224 & 0.15163 & 0.9327 & 93.71\% \\
\text{Linear Regression (Baseline)} & 0.30011 & 0.38374 & 0.5690 & 308.46\% \\
\hline
\end{array}$$

### Load Forecasting Performance Comparison
$$\begin{array}{lcccc}
\hline
\textbf{Model} & \textbf{MAE (kW)} & \textbf{RMSE (kW)} & \textbf{R}^2 & \textbf{MAPE (\%)} \\
\hline
\text{RF Leaky Baseline (Contemporaneous Leakage Demo)} & 0.01591 & 0.02316 & 0.9993 & 2.29\% \\
\textbf{Random Forest (Scientifically Approved Production)} & \mathbf{0.33206} & \mathbf{0.48383} & \mathbf{0.5929} & \mathbf{42.59\%} \\
\text{XGBoost (Lightweight Memory Alternative)} & 0.34244 & 0.49191 & 0.5792 & 44.04\% \\
\text{Support Vector Regression (SVR)} & 0.34534 & 0.51168 & 0.5447 & 39.84\% \\
\text{Linear Regression (Baseline)} & 0.36821 & 0.51913 & 0.5313 & 48.00\% \\
\text{Decision Tree} & 0.37114 & 0.54485 & 0.4837 & 45.52\% \\
\hline
\end{array}$$

### Production Model Designation:
- **Random Forest (`rf_corrected.joblib`)** is the authoritative, scientifically approved primary production model for both Solar and Load forecasting pipelines.
- It achieves the highest test $R^2$ ($0.9547$ solar, $0.5929$ load) and lowest MAE/RMSE across all corrected algorithms.
- **Methodology Rule:** We **do not replace** the Random Forest model with XGBoost in the codebase. Random Forest remains the configured default in `backend/app/config.py`.

---

## 3. Deployment Memory Strategy (Render Web Service)

Live process profiling on Python 3.14 reveals the exact memory footprint of loaded models:
- **FastAPI Baseline RSS:** $45.14\text{ MB}$
- **Solar Random Forest (`rf_corrected.joblib`):** $+273.91\text{ MB}$ $\rightarrow 319.05\text{ MB}$
- **Load Random Forest (`rf_corrected.joblib`):** $+294.70\text{ MB}$ $\rightarrow 613.75\text{ MB}$
- **Total Startup RAM with Random Forest:** **$613.75\text{ MB}$**

### Cloud Hosting Tier Requirements

1. **Render Starter Plan (1 GB RAM or higher) — Recommended:**
   - Supports the full Random Forest ensemble models ($614\text{ MB}$ RAM footprint) and SHAP TreeExplainer operations with comfortable headroom ($>380\text{ MB}$ free memory).

2. **Render Free Tier (512 MB RAM ceiling) — Alternative Configuration:**
   - Loading $613.75\text{ MB}$ into a $512\text{ MB}$ container causes an OOM SIGKILL failure.
   - If hosting on a strictly free tier, the application configuration allows overriding model paths via environment variables without modifying source code:
     ```env
     SOLAR_MODEL_PATH=ml/solar/models/xgboost_corrected.joblib
     LOAD_MODEL_PATH=ml/load/models/xgboost_corrected.joblib
     ```
   - XGBoost RAM footprint: **$241.29\text{ MB}$ total**, running smoothly within the $512\text{ MB}$ ceiling with minimal performance delta ($\Delta R^2_{\text{solar}} = -0.0016$, $\Delta R^2_{\text{load}} = -0.0137$).

---

## 4. Deterministic Model Reproduction

All trained models can be completely reproduced from scratch using the raw datasets and automated training scripts:

```bash
# 1. Train Solar Forecasting Models (Generates all 6 solar model .joblib files + metrics + plots)
python ml/solar/scripts/train_solar_models.py

# 2. Train Load Forecasting Models (Generates all 6 load model .joblib files + metrics + plots)
python ml/load/scripts/train_load_models.py

# 3. Run Uncertainty Quantification & Risk Decision Module
python ml/risk_module/scripts/phase4_risk_module.py

# 4. Generate TreeSHAP Explainability Plots
python ml/xai/scripts/run_shap_analysis.py
```

---

## 5. Artifact Classification Summary

- **Tracked in Standard Git:** All Python, TypeScript, SQL, and C++ source files, datasets (`Dataset/*.csv`), metrics JSON/CSVs, result plots, wiring diagrams, documentation, and models $< 50\text{ MB}$.
- **Tracked via Git LFS:** `ml/load/models/rf_corrected.joblib` ($165.58\text{ MB}$), `ml/solar/models/rf_corrected.joblib` ($58.91\text{ MB}$).
- **Ignored from Git:** `.env`, `.env.local`, `node_modules/`, `dist/`, `__pycache__/`, `.pytest_cache/`, `.venv/`, `.vscode/`, `.idea/`, `.DS_Store`.
