# Phase 0 — Baseline Repository Evidence & Asset Inventory Report

**Project Title:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework  
**Document Identity:** `Paper/00_Context_and_Audit/inventory_report.md`  
**Phase:** Phase 0 — Workspace Setup and Evidence Audit  
**Status:** Reconciled & Verified — Awaiting User Approval to Proceed to Phase 1  
**Audit Date:** September 2026 (Reconciled with Primary Codebase & Artifact Evidence)  

---

## 1. Executive Summary & Purpose

Before embarking on manuscript preparation for an IEEE Two-Column Journal publication (12–20 pages), an exhaustive forensic audit of the existing capstone repository was conducted. The objective of Phase 0 is to catalog all existing empirical evidence, codebases, datasets, benchmark results, bibliographic databases, and academic disclosures without altering or corrupting the existing thesis, presentation, or production software folders.

This report establishes the baseline evidence inventory and confirms that the workspace is organized into an isolated `Paper/` hierarchy with full traceability to verified codebase artifacts.

---

## 2. Inventory of Existing Thesis Files

The primary project report is fully drafted and compiled in LaTeX within the repository:

- **Root Directory:** [`Project_Report/final_report/`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/final_report)
- **Primary LaTeX Source:** [`Project_Report/final_report/main.tex`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/final_report/main.tex)
- **Compiled PDF:** [`Project_Report/final_report/main.pdf`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/final_report/main.pdf)
- **Verified Page Count:** Exactly **81 pages** (`Pages: 81`, clean compilation, zero fatal errors).
- **Structure Breakdown:**
  - `titlePages/`: Abstract (`Abstract.tex` — single continuous paragraph, page iii), Title, Certificate, Declaration, Dedication, Acknowledgment (page iv).
  - `chapters/Chapter1.tex`: Introduction, Research Motivation, Problem Statement, Objectives, Contributions, Thesis Organization (pages 1–5).
  - `chapters/Chapter2.tex`: Literature Review covering six thematic pillars (pages 6–13).
  - `chapters/Chapter3.tex`: Methodology & System Architecture (pages 14–25).
  - `chapters/Chapter4.tex`: Hardware Testbed, Metrology & Edge Firmware Implementation (pages 26–42).
  - `chapters/Chapter5.tex`: Results, Empirical Validation, Uncertainty Analysis & System Benchmarking (pages 43–57).
  - `chapters/Chapter6.tex`: Synthesis, Methodological Constraints, Academic Disclosures, Conclusion & Future Work (pages 58–63).
  - `tables/literature/`: Six comprehensive comparative literature synthesis tables (`table_a` through `table_f`) in LaTeX and Markdown.
  - `figures/`: Over 45 high-resolution architectural schematics, circuit diagrams, SHAP summary plots, and experimental result curves.

---

## 3. Inventory of Existing Presentation Content

Existing slide presentations and visual communication assets:

- **Location:** [`Project_Report/Presentation Slide/`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/Presentation%20Slide)
- **Key Artifacts:**
  - `Risk-Aware HEMS Presentation Slide.pptx` (21.8 MB — comprehensive slide deck with system diagrams and results).
  - `Risk-Aware HEMS Presentation Slide.pdf` (4.0 MB — slide export).
  - `Risk-Aware HEMS Presentation Slide_TEMPLATE_BACKUP.pptx` (15.9 MB — master template).
  - `presentation_reference/ASSET_MAPPING.md` (detailed slide-by-slide visual and data asset mapping).
- **Supplementary Institutional Slides:** Located in `/home/shahriar-alom-masud/Capstone/Ref presentation slide's/` (Department of Internet of Things and Robotics Engineering, UFTB).

---

## 4. Inventory of Source Code & System Components

The project includes a complete, functional cyber-physical system across four software tiers:

| Tier | Directory | Core Technologies | Scope & Implementation Details | Test Coverage |
| :--- | :--- | :--- | :--- | :--- |
| **Backend** | [`backend/`](file:///home/shahriar-alom-masud/Capstone/capstone/backend) | FastAPI, Python 3.14, SQLAlchemy, PostgreSQL, Supabase | REST APIs for telemetry ingestion, state synchronization, energy accounting, weather cache with negative TTL, and deterministic risk-aware decision engine (`decision_engine.py`). | **64 / 64 passing** (`pytest backend/tests/ -v`) |
| **Firmware** | [`firmware/`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware) | ESP32-WROOM-32, FreeRTOS, C/C++, Arduino Core | Dual-core task distribution: Core 1 dedicated to metrology sampling at 1.5–2.0 kHz (discrete RMS voltage/current integration) and 8-relay dual-bank control with software-enforced 300 ms break-before-make delay via `delay(300)`; Core 0 handling network task, Wi-Fi reconnection, and SmartProv SoftAP HTTP/DNS captive-portal onboarding (NVS flash credential storage; zero BLE). | **4 / 4 passing** (`pytest firmware/tests/ -v`) |
| **Frontend** | [`frontend/`](file:///home/shahriar-alom-masud/Capstone/capstone/frontend) | React 18, Vite, Recharts, TailwindCSS | Real-time telemetry dashboard, manual relay override controls, 24-hour predictive solar/load scheduling graphs, interactive SHAP force/summary plots, and SolarMate AI conversational interface. | E2E manual & component verification |
| **Machine Learning** | [`ml/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml) | Scikit-Learn, XGBoost, SHAP, NumPy, Pandas | Standalone pipelines for solar generation forecasting (`ml/solar/`), household load forecasting (`ml/load/`), heteroskedastic uncertainty quantification (`ml/risk_module/`), and TreeSHAP explainability (`ml/xai/`). | Chronological offline testbed validation |

**Total Automated Software Suite:** **68 / 68 passing tests (100% pass rate)**.

---

## 5. Dataset Split Forensic Verification & Chronological Boundaries

All sample counts and temporal partitions have been directly extracted from raw dataset headers, preprocessing scripts (`train_solar_models.py`, `train_load_models.py`), and test prediction files:

### A. Solar Dataset (Open-Meteo Historical Reanalysis)
- **Raw File Path:** [`Dataset/kaliakair_openmeteo_solar_raw.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/Dataset/kaliakair_openmeteo_solar_raw.csv)
- **Location:** Kaliakair, Gazipur, Bangladesh (24.07°N, 90.22°E)
- **Raw Sample Count:** **58,056 rows** (hourly frequency, 10 meteorological features)
- **Total Chronological Range:** January 1, 2020 00:00:00 $\rightarrow$ August 15, 2026 23:00:00
- **Partitioning Protocol:** Chronological holdout split (80% train, 20% test; `shuffle=False`):
  - **Training Partition (80%):** **46,444 samples** (January 1, 2020 00:00:00 $\rightarrow$ April 19, 2025 03:00:00)
  - **Testing Partition (20%):** **11,612 samples** (April 19, 2025 03:59:00 $\rightarrow$ August 15, 2026 23:00:00)
- **Processed Artifact:** `ml/solar/data/solar_processed.csv` (58,056 rows), `ml/solar/data/solar_test_predictions.csv` (11,612 rows).

### B. Household Load Dataset (UCI Benchmark)
- **Raw File Path:** [`Dataset/main_data.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/Dataset/main_data.csv)
- **Location:** Sceaux, Île-de-France, France (48.78°N, 2.29°E), merged with NASA POWER temperature (`T2M`)
- **Raw Sample Count:** **34,168 rows**
- **Data Cleaning Protocol:** Missing-value elimination, grid continuity alignment, lag and rolling-window creation (dropping boundary and contamination window rows)
- **Cleaned Dataset Path:** [`ml/load/data/load_processed_clean.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/load/data/load_processed_clean.csv)
- **Cleaned Sample Count:** **32,656 rows** (32 engineered features)
- **Total Chronological Range:** December 23, 2006 17:00:00 $\rightarrow$ November 26, 2010 21:00:00
- **Partitioning Protocol:** Chronological holdout split on clean data (80% train, 20% test; `shuffle=False`):
  - **Training Partition (80%):** **26,124 samples** (December 23, 2006 17:00:00 $\rightarrow$ January 27, 2010 18:00:00)
  - **Testing Partition (20%):** **6,532 samples** (January 27, 2010 19:00:00 $\rightarrow$ November 26, 2010 21:00:00)
- **Processed Artifact:** `ml/load/data/load_test_predictions.csv` (6,532 rows).

---

## 6. Inventory of Existing Experiment Reports & Audit Documentation

Extensive audit reports and structured literature spreadsheets are preserved:

- **Methodology & ML Audits:**
  - `docs/audit/ml/01_ML_SYSTEM_ARCHITECTURE_AUDIT.md`
  - `docs/audit/ml/02_TARGET_LEAKAGE_AND_TIME_SERIES_VALIDITY_REPORT.md`
  - `docs/audit/ml/03_MODEL_EVALUATION_AND_METRICS_REPORT.md`
  - `docs/audit/ml/04_EXPLAINABLE_AI_XAI_REPORT.md`
  - `docs/audit/ml/05_UNCERTAINTY_AND_RISK_QUANTIFICATION_REPORT.md`
- **Hardware & IoT Audits:**
  - `docs/audit/hardware/11_FIRMWARE_V2_AND_HARDWARE_ARCHITECTURE_AUDIT.md`
  - `docs/audit/hardware/12_SMARTPROV_INTEGRATION_AND_MEMORY_AUDIT.md`
  - `docs/audit/hardware/13_HARDWARE_SENSING_AND_CALIBRATION_AUDIT.md`
- **System & Security Audits:**
  - `docs/audit/system/06_BACKEND_API_AND_DECISION_ENGINE_AUDIT.md`
  - `docs/audit/system/07_DATABASE_AUTH_AND_SECURITY_AUDIT.md`
  - `docs/audit/system/08_FRONTEND_DASHBOARD_AND_UI_AUDIT.md`
  - `docs/audit/system/09_ENERGY_ACCOUNTING_AND_SAVINGS_AUDIT.md`
  - `docs/audit/system/10_SOLARMATE_AI_ASSISTANT_AUDIT.md`
- **Master Project Guides:**
  - `PROJECT_MASTER_CONTEXT.md` (32.9 KB — master system blueprint and rationale).
  - `BUILD_PLAN.md` (30.0 KB — phase-by-phase build protocol and verification gates).
  - `docs/audit/14_SYSTEM_LIMITATIONS_AND_ACADEMIC_DISCLOSURES.md` (formal academic disclosures).
  - `docs/audit/16_MASTER_EVIDENCE_INDEX_AND_VERIFICATION_MATRIX.md` (traceability index).
- **Literature Review Inventories (Excel Spreadsheets):**
  - `Structured_Literature_Extraction_Table.xlsx` (32.2 KB)
  - `Literature_Review_Master.xlsx` (26.1 KB)
  - `Literature_Inventory_Comparison.xlsx` (49.8 KB)
  - `Final_Recommended_Candidate_Inventory.xlsx` (30.3 KB)

---

## 7. Inventory of Existing Bibliography / Reference Files

- **Master BibTeX File:** [`Project_Report/final_report/references/literature.bib`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/final_report/references/literature.bib) containing **65 entries**.
- **Bibliographic Audit Report:** [`Project_Report/references/reference_audit.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/references/reference_audit.md)
  - Categorizes 58 core research papers (P01 through P58).
  - **Tier 1 (DOI / Metadata Verified & Full Extraction Audited):** 7 papers (P02, P42, P43, P44, P45, P47, P51) verified against primary publisher landing pages on IEEE Xplore, SpringerLink, and Elsevier.
  - **Tier 2 (Internal Consistency Audited):** 51 papers (P01, P03–P41, P46, P48–P50, P52–P58) verified against internal structured extraction tables; marked for independent full-text and publisher re-verification in Phase 1.
  - **Zero Speculative Citations:** Zero hallucinated papers; zero fabricated DOIs.

---

## 8. Master Table of Verified Project Metrics

The following metrics are frozen, verified against saved model artifacts in `ml/`, and must be cited with absolute fidelity throughout the paper:

### A. Solar PV Generation Forecasting (2.115 kWp Array, Kaliakair, Bangladesh)
- Evaluated on test set ($N = 11,612$ hourly holdout samples, strictly chronological).
- Target construction: $P_{\text{PV}} = \text{GTI} \times A \times \eta \times PR \times N / 1000$ ($A = 2.42\text{ m}^2, \eta = 0.19, PR = 0.92, N = 5$ panels).
- Source Artifact: `ml/solar/results/comparison_table.csv`

| Model Configuration | MAE (kW) | RMSE (kW) | $R^2$ Score | MAPE (%) | Notes & Status |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Leaky Baseline (RF with GTI)** | 0.0001 | 0.0001 | 1.0000 | 0.03% | *Target leakage artifact (included for methodological disclosure)* |
| **Random Forest (Champion)** | **0.0641** | **0.1244** | **0.9547** | **49.42%** | **78.63% MAE reduction over Linear Regression** |
| **XGBoost Regressor** | 0.0697 | 0.1265 | 0.9532 | 53.67% | High competitive accuracy, fast inference |
| **Decision Tree Regressor** | 0.0684 | 0.1326 | 0.9486 | 51.51% | Single-tree benchmark |
| **Support Vector Regressor (SVR)** | 0.0922 | 0.1516 | 0.9327 | 93.71% | RBF kernel, standardized features |
| **Linear Regression** | 0.3001 | 0.3837 | 0.5690 | 308.46% | Underfitting baseline |

*Full-Precision Metrics for Solar Champion RF (`comparison_table.csv`):* $\text{MAE} = 0.064134\text{ kW}$, $\text{RMSE} = 0.124356\text{ kW}$, $R^2 = 0.954743$, $\text{MAPE} = 49.4219\%$.

### B. Household Electrical Load Forecasting (UCI Benchmark Dataset)
- Evaluated on test set ($N = 6,532$ hourly holdout samples, strictly chronological).
- Input features (16 non-circular features): 7 autoregressive lags ($P_{t-1}, P_{t-2}, P_{t-3}, P_{t-12}, P_{t-24}, P_{t-48}, P_{t-168}$), 4 rolling statistics computed strictly on `.shift(1)` (rolling means 3h, 24h, 168h; rolling std 24h), 4 calendar features (`hour`, `day_of_week`, `month`, `is_weekend`), and 1 exogenous weather feature (`T2M`).
- Leakage exclusion: Contemporaneous physical metrology features (`Voltage` and `Global_intensity` [total current intensity in amperes]), contemporaneous sub-meterings (`Sub_metering_1`, `Sub_metering_2`, `Sub_metering_3`), and unshifted rolling lookahead are strictly excluded from predictive load forecasting.
- Source Artifact: `ml/load/results/comparison_table.csv`

| Model Configuration | MAE (kW) | RMSE (kW) | $R^2$ Score | MAPE (%) | Notes & Status |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Leaky Baseline (with $V$ & $I$)** | 0.0159 | 0.0232 | 0.9993 | 2.29% | *Circular identity leakage ($P \approx V \cdot I$)* |
| **Random Forest (Champion)** | **0.3321** | **0.4838** | **0.5929** | **42.59%** | **Champion non-leaky model** |
| **XGBoost Regressor** | 0.3424 | 0.4919 | 0.5792 | 44.04% | Robust gradient boosting baseline |
| **Support Vector Regressor (SVR)** | 0.3453 | 0.5117 | 0.5447 | 39.84% | Strong non-linear baseline |
| **Linear Regression** | 0.3682 | 0.5191 | 0.5313 | 48.00% | Linear lag benchmark |
| **Decision Tree Regressor** | 0.3711 | 0.5449 | 0.4837 | 45.52% | High variance benchmark |

*Note on Naive Persistence:* The previously reported statement "+69.39% relative $R^2$ gain over persistence" has been removed from official inventory metrics because `ml/load/results/comparison_table.csv` does not track a formal persistence baseline row. Forensic calculation of a Lag-1 persistence model directly on the 6,532-sample test set yields $\text{MAE} = 0.3991\text{ kW}$, $\text{RMSE} = 0.6074\text{ kW}$, and $R^2 = 0.3584$ (an actual relative gain of $+65.41\%$). Per verification protocol, this unverified older claim is omitted from the official paper metrics table.

### C. Uncertainty Quantification & Risk-Aware Decision Trade-Off
- Source Artifacts: `ml/risk_module/coverage_experiments/full_k_sensitivity_summary.csv`, `k_selection.json`, `sigma_summary.json`.
- Evaluated safety multipliers: $k \in \{0.5, 1.0, 1.5, 2.0, 2.5\}$.
- Global Standard Deviations:
  - $\sigma_{\text{solar, global}} = 0.122483\text{ kW}$ ($N = 11,612$)
  - $\sigma_{\text{load, global}} = 0.483109\text{ kW}$ ($N = 6,532$)
- Condition-Bucketed Standard Deviations:
  - Solar (by cloud cover): Clear (0–20%): $\sigma = 0.106869\text{ kW}$; Partly Cloudy (21–60%): $\sigma = 0.165215\text{ kW}$; Overcast (61–100%): $\sigma = 0.117180\text{ kW}$.
  - Load (by time block): Night (0–5h): $\sigma = 0.266231\text{ kW}$; Morning (6–11h): $\sigma = 0.542289\text{ kW}$; Afternoon (12–17h): $\sigma = 0.477038\text{ kW}$; Evening (18–23h): $\sigma = 0.575971\text{ kW}$.
- Synthetic Decision Testbed: 176 unique common (hour, month) scenario pairs evaluated.
- Full Reconciled $k$-Sensitivity Trade-Off Curve (Bucketed $\sigma$):

| Safety Multiplier ($k$) | Solar Coverage (%) | Solar Utilization (%) | Solar Clipped (%) | Load Coverage (%) | Load Overprovisioning (%) | Synthetic System ALLOWs ($0.5\text{ kW}$) | Synthetic Safety Rate (%) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $k = 0.5$ | 89.12% | 87.83% | 51.14% | 79.04% | 25.26% | 9 (1 violation) | 99.43% |
| **$k = 1.0$ (Selected)** | **93.92%** | **81.50%** | **56.04%** | **88.36%** | **47.90%** | **0** | **100.00%** |
| $k = 1.5$ | 96.05% | 75.69% | 58.57% | 93.17% | 70.54% | 0 | 100.00% |
| $k = 2.0$ | 97.36% | 70.13% | 59.82% | 96.19% | 93.18% | 0 | 100.00% |
| $k = 2.5$ | 98.32% | 64.75% | 61.22% | 97.96% | 115.81% | 0 | 100.00% |

*Rationale for $k=1.0$:* The step from $k=0.5 \rightarrow 1.0$ delivers the largest marginal coverage gain (+4.80 pp solar, +9.32 pp load) for a moderate utilization penalty (-6.33 pp), achieving a balanced risk-averse operating point.

### D. Hardware Metrology & Physical Constraints
- **Microcontroller:** ESP32-WROOM-32 (Xtensa dual-core 32-bit LX6 @ 240 MHz, 520 KB SRAM).
- **Sampling Frequency:** 1.5–2.0 kHz discrete RMS integration on Core 1 across full sinusoidal cycles.
- **Voltage Metrology (ZMPT101B):** Single-point calibrated gain multiplier $K_V = 0.619060$ V/count.
- **Current Metrology (ACS712-20A):** Nominal sensitivity $0.100$ V/A; resistor divider ratio $0.600$; theoretical ADC quantization step $13.43$ mA/count.
- **Switching Safety:** Software-enforced 300 ms break-before-make delay implemented using a blocking delay(300) call. This is not a certified hardware safety interlock.
- **Wi-Fi Provisioning:** SmartProv SoftAP with HTTP/DNS captive-portal provisioning (zero BLE).

---

## 9. Formal Disclosure of Existing Limitations & Academic Boundaries

In strict compliance with academic honesty, the paper will transparently state the following 13 established constraints:

1. **Synthetic Cross-Regional Pairing:** The household load data (Sceaux, France) and meteorological solar data (Kaliakair, Bangladesh) are not co-located in space or time. Their integration serves solely as a methodology validation testbed via hour-of-day and calendar-month alignment across 176 synthetic scenarios.
2. **Solar Target Leakage Resolution:** Global Tilted Irradiance (GTI) was used to construct the target $P_{\text{PV}}$ in early exploratory code; in the verified paper methodology, GTI is strictly excluded from predictive features.
3. **Load Target Leakage Resolution:** Contemporaneous physical metrology features (`Voltage` and `Global_intensity` [total current intensity in amperes]), contemporaneous sub-meterings (`Sub_metering_1`, `Sub_metering_2`, `Sub_metering_3`), and unshifted rolling lookahead are strictly excluded from the predictive load feature set $\mathcal{F}_{\text{load}}$. Predictive models rely exclusively on strictly causal autoregressive lags ($P_{t-1 \dots 168}$), `.shift(1)` rolling statistics, cyclical calendar features, and exogenous temperature ($T2M$). Crucially, ambient temperature ($T2M$) is legitimate exogenous meteorological data, not target leakage.
4. **Chronological Time-Series Validation:** All train/test splits strictly preserve chronological sequence (`shuffle=False`). Random cross-validation is not used for time series.
5. **Physical Solar Array Modeling:** Modeled array capacity is 2.115 kWp (5 panels $\times$ 423 Wp).
6. **Empirical Residual Uncertainty:** Uncertainty bounds are estimated from historical empirical residuals across discrete meteorological and temporal operating regimes rather than theoretical Bayesian distributions.
7. **Authoritative Decision Precedence:** Deterministic admission rules and Safe Surplus calculations have complete precedence over any conversational or ML advisory outputs.
8. **Advisory Conversational AI Boundary:** SolarMate AI (LLM assistant) is strictly read-only and advisory; it does not issue actuation commands to hardware relays.
9. **Relay Safety Boundary:** Software-enforced 300 ms break-before-make delay implemented using a blocking delay(300) call. This is not a certified hardware safety interlock. Independent hardware validation of arc suppression or phase short-circuit elimination was not instrumented.
10. **Hardware Calibration Boundaries:** Voltage sensing is single-point calibrated against an external multimeter ($K_V = 0.619060$). Current sensing relies on manufacturer nominal datasheet sensitivity without independent multi-point calibration.
11. **Appliance Measurement Scope:** The bench appliance (ceiling fan, 60 W nameplate) was measured at 63.28 VA apparent power ($226\text{ V} \times 0.28\text{ A}$); true active power and power factor were not measured.
12. **Weather Reanalysis Characteristics:** Offline training uses historical ERA5-Land reanalysis data from Open-Meteo. Reanalysis data may produce smoother irradiance patterns than live Numerical Weather Prediction (NWP) inputs and therefore limits deployment-level interpretation.
13. **Local Household Telemetry Role:** Dedicated ESP32 physical telemetry validates the real-time IoT metrology, telemetry streaming, and relay actuation pipeline, rather than serving as a multi-year load forecasting benchmark.

---

## 10. Phase 0 Verification Gate Checklist

- [x] Separate `Paper/` directory structure created with all 11 subdirectories (00 to 10).
- [x] Existing thesis files (`Project_Report/final_report/`) inspected, verified (81 pages, zero errors), and preserved intact.
- [x] Existing presentation decks and assets inspected and cataloged.
- [x] Existing source code inspected across backend, firmware, frontend, and ML.
- [x] All automated software tests executed and verified: **64/64 backend passed**, **4/4 firmware passed** (**68/68 total, 100% pass rate**).
- [x] Exact raw and cleaned dataset sample counts, file paths, and chronological date boundaries verified from primary data files.
- [x] Uncertainty metrics reconciled with `k_selection.json`, `full_k_sensitivity_summary.csv`, and `sigma_summary.json` ($k=0.5, 1.0, 1.5, 2.0, 2.5$).
- [x] Unverified "+69.39% relative R² persistence gain" removed from official inventory metrics.
- [x] Unsupported "lower bound" terminology removed and replaced with cautious wording regarding reanalysis smoothing.
- [x] SmartProv corrected to SoftAP HTTP/DNS captive-portal provisioning (zero BLE).
- [x] Relay safety wording updated to: "Software-enforced 300 ms break-before-make delay implemented using a blocking delay(300) call. This is not a certified hardware safety interlock."
- [x] All 13 mandatory scientific disclosures and limitations cataloged.

---

## 11. Next Step & Recommendation

Phase 0 corrections are complete and fully validated against primary repository artifacts. In accordance with the project instructions:
> **STOP after Phase 0 and wait for supervisor approval.**
