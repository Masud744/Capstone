# Independent Scientific Audit and Reproducibility Validation Report

**Project Title:** Solar-Aware Home Energy Management System (Solar-Aware HEMS)  
**Manuscript Title:** *Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework*  
**Authors:** Shahriar Alom Masud, Mehedi Hasan Shohid, and Farzana Akter  
**Target Venue:** IEEE Transactions / IEEE Access Style Two-Column Journal Manuscript  
**Target Report File:** `VALIDATION_REPORT.md`  
**Date of Audit:** September 23, 2026  
**Auditor Roles:** Independent Scientific Auditor, Senior Journal Reviewer, Reproducibility Engineer  

---

## SECTION 1: EXECUTIVE SUMMARY

### 1.1 Overall Validation Status
The **Solar-Aware HEMS** project is an advanced, well-engineered, and thoroughly documented cyber-physical research effort. Unlike typical simulation-only home energy management papers, this project spans the complete engineering lifecycle: raw meteorological and electrical time-series preprocessing, non-circular machine learning forecasting, empirical uncertainty quantification (UQ), cooperative game-theoretic explainable AI (TreeSHAP), full-stack cloud and dashboard software, and a custom dual-core ESP32 embedded edge testbed with discrete RMS AC metrology and transfer-switching relays.

The project demonstrates high algorithmic reproducibility:
* All machine learning models, training pipelines, and data preprocessing scripts run deterministically from fixed random seeds.
* A comprehensive regression test suite comprising **68 automated tests** (64 backend/cloud integration tests and 4 embedded firmware mathematical tests) passes with a **100% pass rate** (`68 passed, 0 failed`).
* The central methodological thesis—that deterministic point forecasting causes unbudgeted grid imports, and that conservative uncertainty hedging eliminates unsafe switching decisions—is mathematically sound and empirically demonstrated across 176 test scenarios.

However, the audit identified several **critical scientific boundaries, numerical discrepancies, and reporting misalignments** between the manuscript text, the firmware implementation, and the code-generated results that must be resolved prior to journal submission.

---

### 1.2 Most Serious Scientific Issues

1. **Uncertainty Quantification Calibration on Held-Out Test Residuals (Data Reuse Boundary):**
   * *Finding:* In `ml/risk_module/coverage_experiments/sigma_summary.json`, the empirical standard deviations ($\sigma_{\text{clear}}, \sigma_{\text{overcast}}, \sigma_{\text{night}}, \sigma_{\text{evening}}$) are calculated directly from the held-out test set residuals ($N_{\text{test}} = 11,612$ for solar, $N_{\text{test}} = 6,532$ for load), and empirical coverage is measured on that *same* test set.
   * *Scientific Implication:* This violates the strict separation required for out-of-sample statistical coverage guarantees. While the manuscript's Section X honestly discloses this as an empirical heuristic rather than a formal conformal prediction guarantee, reviewers in statistical or power systems venues will view this as an internal backtest rather than true out-of-sample calibration. A three-way split (Train / Calibration / Test) or formal inductive split-conformal inference is required for theoretical coverage claims.

2. **Synthetic Cross-Regional Dataset Pairing:**
   * *Finding:* The household electrical load demand originates from Sceaux, France (temperate European climate, UCI dataset, 2006–2010), while the solar meteorological data represents Kaliakair, Gazipur, Bangladesh (sub-tropical monsoon climate, Open-Meteo ERA5-Land reanalysis, 2020–2026). The decision engine evaluation pairs these datasets synthetically using 176 unique common `(hour_of_day, month)` calendar keys.
   * *Scientific Implication:* The 176 evaluation scenarios represent a synthetic algorithmic simulation testbed, not co-located microgrid measurements. There are no authentic physical correlations between rooftop solar generation in Kaliakair and appliance consumption habits in Sceaux (e.g., cloud cover causing occupants to switch on indoor lighting). The manuscript acknowledges this in Section X, but the operational decision evaluation in Section IX must continuously remind readers that this is a simulated stress-test.

3. **Disclosed vs. Actual Hyperparameters in Model Architecture Table:**
   * *Finding:* Table II in the manuscript (`05_forecasting_models.tex`, lines 58–62) lists the Random Forest configuration as $B=100$ trees, $d_{\max}=15$, $n_{\text{split}}=5$, and XGBoost as $M=100$ estimators, $\eta=0.05$, $d_{\max}=6$. However, inspection of the actual saved models (`rf_corrected.joblib`, `xgboost_corrected.joblib`) reveals:
     * Solar RF: $B=200$, $d_{\max}=15$, $n_{\text{split}}=2$.
     * Solar XGBoost: $M=200$, $d_{\max}=8$, $\eta=0.10$.
     * Load RF: $B=300$, $d_{\max}=20$, $n_{\text{leaf}}=3$, $n_{\text{split}}=2$.
     * Load XGBoost: $M=300$, $d_{\max}=10$, $\eta=0.08$.
   * *Scientific Implication:* The manuscript publishes stale or generic hyperparameter descriptions that do not match the serialized models used to produce the reported benchmarks.

---

### 1.3 Numerical Inconsistencies Identified

1. **Naive Persistence Baseline for Household Load:**
   * Manuscript Section IX-B (Table II & text line 82) reports: $\text{MAE} = 0.4410\text{ kW}$, $\text{RMSE} = 0.6384\text{ kW}$, $R^2 = 0.3500$, $\text{MAPE} = 58.20\%$.
   * Independent recalculation on the held-out test partition ($N=6,532$) yields: $\text{MAE} = 0.399100\text{ kW}$, $\text{RMSE} = 0.607364\text{ kW}$, $R^2 = 0.358416$, $\text{MAPE} = 45.28\%$.
   * *Cause:* The value $0.4411\text{ kW}$ was computed across the *full* dataset ($N=32,660$), rather than the held-out test partition. The relative $R^2$ improvement over persistence is actually $+65.41\%$ (relative to $0.3584$), rather than $+69.39\%$.

2. **Clean Row Accounting Discrepancy in Load Dataset:**
   * Manuscript Section V-B (line 72) states: *"Household Load Benchmark (32,656 records): Training split... (N_train = 26,124); testing split... (N_test = 6,532)"*.
   * Actual clean dataset (`load_processed_clean.csv`) contains **32,660 rows** ($N_{\text{train}} = 26,128$, $N_{\text{test}} = 6,532$). There is a minor 4-row discrepancy in the stated training count.

3. **TreeSHAP Base Value Precision:**
   * Manuscript Section IX-C reports Solar RF base value $\phi_0 = 0.430403\text{ kW}$ and Load RF base value $\phi_0 = 1.109187\text{ kW}$.
   * Saved audit file (`shap_verification.json`) records $\phi_0 = 0.430116\text{ kW}$ (Solar) and $\phi_0 = 1.109232\text{ kW}$ (Load). The differences ($\Delta \approx 0.000287\text{ kW}$ and $0.000045\text{ kW}$) stem from unweighted vs. weighted tree traversal expectations.

---

### 1.4 Reproducibility Status
* **Core ML Training:** Fully reproducible via `python ml/solar/scripts/train_solar_models.py` and `python ml/load/scripts/train_load_models.py`.
* **Risk & Decision Engine:** Fully reproducible via `python ml/risk_module/scripts/phase4_risk_module.py` and `python ml/risk_module/scripts/device_power_sensitivity.py`.
* **Explainable AI (TreeSHAP):** Fully reproducible via `python ml/xai/scripts/run_shap_analysis.py`.
* **Automated Test Suite:** 68/68 unit and regression tests pass deterministically under Pytest in 16.75 seconds.
* **LaTeX Manuscript Compilation:** Compiles with 0 errors to exactly 18 pages using `pdflatex`.

---

### 1.5 Citation Problems
* Active citations in `references.bib` total 54 entries, all of which are cited in the manuscript.
* However, a deep audit against Crossref metadata revealed that earlier revisions cited several papers whose actual subject matter diverged from the in-text context:
  * `p05_zhang2024preoptimizationassisted`: A commercial freight truck hybrid powertrain paper cited for residential home energy management.
  * `p12_zhou2026improved` and `p13_lakshmaiya2026adaptive`: Solar PV decomposition forecasting papers grouped into a citation cluster for Deep Reinforcement Learning microgrid dispatch.
  * `p15_perera2024dayahead`: A regional solar CNN paper cited for Model Predictive Control.
  * *Status:* The active manuscript text in `Paper/06_Manuscript/sections/02_related_work.tex` has already pruned these misattributions from the main text, but `references.bib` retains unused legacy keys that should be cleaned.

---

### 1.6 Hardware Validation Limitations
1. **Discrepancy Between Text and Firmware Pin Configuration:**
   * Manuscript Section VIII-A states: *"GPIO 25--27 and GPIO 14 capture debounced manual SPDT source-selector inputs (3.3V internal pull-up, 40 ms debounce filter)"*.
   * Firmware source code (`firmware/config.h`, lines 82–85, and `control_switches.cpp`, line 18) implements:
     `PIN_SOURCE_SELECTOR_LOAD1 = 26`, `LOAD2 = 27`, `LOAD3 = 32`, `LOAD4 = 33`, configured as `INPUT_PULLDOWN`.
   * The text in Section VIII-A must be corrected to match the physical GPIO mapping and pulldown circuitry.
2. **Software Break-Before-Make vs. Certified Mechanical Transfer Switch:**
   * The 300 ms dead-time is enforced purely via a FreeRTOS software `delay(300)` on ESP32 Core 1.
   * Software dead-time cannot detect or protect against mechanically welded relay contacts, contact bounce, or microcontroller brownout lockup. It does not meet UL 1008 or IEEE 1547 transfer equipment certifications. The manuscript correctly disclaims this in Section VIII-E and Section X, and this disclaimer must be rigorously preserved.
3. **Sensor Metrology Constraints:**
   * AC Voltage metrology (ZMPT101B) was calibrated against a DMM at a single operating point ($225.00\text{ V}$), yielding a documented $1.40\%$ residual offset.
   * AC Current metrology (ACS712-20A) was **not** calibrated on a multi-point bench instrument; it relies on nominal datasheet sensitivity ($0.100\text{ V/A}$) with a $50\text{ mA}$ software noise cutoff.
   * The bench validation on a Walton table fan recorded apparent power ($S = 63.28\text{ VA}$); true active power ($P_{\text{real}}$) and power factor ($\text{PF}$) could not be verified due to lack of phase-angle instrumentation.

---

### 1.7 Manuscript Improvement Priorities
1. **Priority 1 (Must Fix):** Correct Table II hyperparameter entries to match serialized models ($B=200/300$, $d_{\max}=15/20$, etc.).
2. **Priority 2 (Must Fix):** Update Section VIII-A hardware pin text from GPIO 25–27, 14 (pull-up) to GPIO 26, 27, 32, 33 (`INPUT_PULLDOWN`).
3. **Priority 3 (Must Fix):** Correct the load persistence baseline in Table IV and Section IX-B to the true test-set values ($\text{MAE}=0.3991\text{ kW}, R^2=0.3584$).
4. **Priority 4 (Essential Transparency):** Maintain prominent disclosure in Section IX that the 176 decision matrix scenarios are synthetically aligned pairs rather than co-located physical microgrid measurements.

---

## SECTION 2: PROJECT AND MANUSCRIPT INVENTORY

### 2.1 Inventory Overview
The project repository contains a complete, self-contained research and engineering archive. All code, datasets, and documentation are organized into structured directories: `Paper/`, `Dataset/`, `ml/`, `backend/`, `firmware/`, `frontend/`, and `docs/`.

### 2.2 Inventory Table

| Category | Component / File Path | Description / Scope | Format / Size | Status |
| :--- | :--- | :--- | :--- | :---: |
| **Manuscript** | `Paper/06_Manuscript/main.tex` | Master LaTeX source file (IEEEtran style) | `.tex` (90 lines) | Active, Verified |
| **Manuscript** | `Paper/06_Manuscript/sections/*.tex` | 11 modular section files (Introduction to Conclusion) | `.tex` (11 files, ~1,500 lines) | Active, Verified |
| **Manuscript** | `Paper/06_Manuscript/references.bib` | Master BibTeX database (active 54 citations) | `.bib` (1,200+ lines) | Active, Verified |
| **Manuscript PDF** | `Paper/06_Manuscript/main.pdf` | Compiled 18-page two-column journal manuscript | `.pdf` (11.2 MB, 18 pages) | Active, Verified |
| **Reference Paper** | `Paper/Referance Paper format/Explainable_AI_Framework_Using_XGBoost...pdf` | Reference publication (Devanathan et al., IEEE Access 2025) | `.pdf` (2.3 MB, 15 pages) | Available, Analyzed |
| **Raw Dataset 1** | `Dataset/kaliakair_openmeteo_solar_raw.csv` | Hourly ERA5-Land reanalysis for Kaliakair, BD (2020–2026) | `.csv` (58,056 rows, 10 cols) | Available, Verified |
| **Raw Dataset 2** | `Dataset/main_data.csv` | UCI Household Electric Power Consumption (Sceaux, France) | `.csv` (34,168 rows, 17 cols) | Available, Verified |
| **Processed Data** | `ml/solar/data/solar_processed.csv` | Processed solar features with physical target ($2.115\text{ kWp}$) | `.csv` (58,056 rows, 14 cols) | Available, Verified |
| **Processed Data** | `ml/load/data/load_processed_clean.csv` | Gap-aware cleaned hourly load dataset (lags + rolling) | `.csv` (32,660 rows, 21 cols) | Available, Verified |
| **Test Predictions** | `ml/solar/data/solar_test_predictions.csv` | Test-set predictions across all 5 candidate models ($N=11,612$) | `.csv` (11,612 rows, 7 cols) | Available, Verified |
| **Test Predictions** | `ml/load/data/load_test_predictions.csv` | Test-set predictions across all 5 candidate models ($N=6,532$) | `.csv` (6,532 rows, 7 cols) | Available, Verified |
| **Trained Models** | `ml/solar/models/*.joblib` | 5 corrected models (RF, XGB, SVR, DT, LR) + 1 leaky baseline | `.joblib` (6 binary files) | Available, Verified |
| **Trained Models** | `ml/load/models/*.joblib` | 5 corrected models (RF, XGB, SVR, DT, LR) + 1 leaky baseline | `.joblib` (6 binary files) | Available, Verified |
| **UQ Experiments** | `ml/risk_module/coverage_experiments/` | $k$-sensitivity sweeps, sigma bucketing, decision matrices | `.csv` / `.json` (18 files) | Available, Verified |
| **XAI Outputs** | `ml/xai/shap_outputs/` | TreeSHAP beeswarm, dependence, waterfall plots, and JSON | `.png` / `.json` (17 files) | Available, Verified |
| **Backend Code** | `backend/app/` | FastAPI cloud server (decision engine, ingest, tariff, auth) | `.py` (12 modules) | Active, Verified |
| **Firmware Code** | `firmware/` (`firmware.ino`, `config.h`, `*.cpp`) | ESP32 FreeRTOS firmware (discrete RMS sampling, relays, BBM) | `.ino` / `.cpp` / `.h` (6 files) | Active, Verified |
| **Web Dashboard** | `frontend/` | React + Vite dashboard (telemetry, lookahead, SolarMate AI) | TypeScript / React | Active, Verified |
| **Automated Tests** | `backend/tests/` & `firmware/tests/` | 68 automated regression tests across cloud and firmware | `.py` (7 test suites) | 68/68 Passed |
| **Missing Materials**| Co-located real solar pyranometer measurements | On-site solar irradiance sensor data in Kaliakair | None | Missing (ERA5 used) |
| **Missing Materials**| Independent multi-point current calibration log | Bench calibration data across multi-point precision ammeter | None | Missing (Nominal used) |

---

## SECTION 3: CLAIM-BY-CLAIM SCIENTIFIC AUDIT

The manuscript makes several major scientific, mathematical, and empirical assertions across its eleven sections. Each assertion was traced to source code, data, and experimental logs.

| Claim ID | Exact Manuscript Claim | Location in Paper | Evidence Source | Evidence Type | Independent Verification Method | Verification Result | Final Status | Reviewer Risk Level | Required Action / Correction |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| **C-01** | *"For solar generation forecasting... champion Random Forest achieves $R^2 = 0.9547$ and $\text{MAE} = 0.0641\text{ kW}$"* | Abstract, l. 63; Sec. IX-A, l. 35 | `ml/solar/results/comparison_table.csv` | Calculated | Re-evaluated predictions against held-out ground truth in test partition | Exact match: $R^2 = 0.954743$, $\text{MAE} = 0.064134\text{ kW}$, $\text{RMSE} = 0.124356\text{ kW}$ | **VERIFIED** | Low | None. Numerically exact. |
| **C-02** | *"Random Forest delivers a 78.63% reduction in MAE over linear regression ($0.3001\text{ kW}$)"* | Sec. IX-A, l. 45 | `ml/solar/results/comparison_table.csv` | Calculated | Recalculated $(0.300105 - 0.064134) / 0.300105 \times 100\%$ | $(0.300105 - 0.064134) / 0.300105 = 78.6295\%$ | **VERIFIED** | Low | None. Exact within rounding. |
| **C-03** | *"For household load forecasting, champion model achieves $R^2 = 0.5929$ and $\text{MAE} = 0.3321\text{ kW}$"* | Abstract, l. 63; Sec. IX-B, l. 72 | `ml/load/results/comparison_table.csv` | Calculated | Re-evaluated load predictions against test partition ($N=6,532$) | Exact match: $R^2 = 0.592867$, $\text{MAE} = 0.332060\text{ kW}$, $\text{RMSE} = 0.483827\text{ kW}$ | **VERIFIED** | Low | None. Numerically exact. |
| **C-04** | *"Outperforming the naive persistence baseline by $+69.39\%$ relative $R^2$ gain"* | Abstract, l. 63; Sec. IX-B, l. 82 | Section IX-B text vs. `test_clean` | Calculated | Recalculated persistence on held-out test set ($N=6,532$) | Test persistence is $R^2 = 0.358416$, yielding $+65.41\%$ relative gain. The reported $+69.39\%$ used $R^2 = 0.3500$. | **PARTIALLY VERIFIED** | Medium | Update text to reflect test-set persistence ($R^2=0.3584, \text{gain}=+65.41\%$). |
| **C-05** | *"Intentionally leaky baseline ($\text{MAE} = 0.000068\text{ kW}, R^2 = 1.000000$)"* | Sec. IX-A, l. 51 | `ml/solar/results/comparison_table.csv` | Simulated | Inspected leaky model output with GTI input feature | $R^2 = 1.000000$, $\text{MAE} = 0.000068\text{ kW}$. Confirms circular target leakage. | **VERIFIED** | Low | None. Disclosed for comparison. |
| **C-06** | *"A heteroskedastic condition-bucketed uncertainty module achieves 93.92% empirical coverage... at $k=1.0$"* | Abstract, l. 63; Sec. IX-D, l. 159 | `ml/risk_module/coverage_experiments/k_selection.json` | Calculated | Recalculated solar test residual coverage under bucketed $\sigma$ | Exactly $93.920083\%$ of test samples fall within $\hat{P} - 1.0 \cdot \sigma_{\text{bucket}} \le P_{\text{actual}}$ | **VERIFIED** | High | Disclose clearly that coverage was evaluated on backtest residuals used to compute $\sigma$. |
| **C-07** | *"Preserving an 81.50% discounted solar generation availability ratio ($\eta_{\text{avail}}$)"* | Abstract, l. 63; Sec. IX-D, l. 159 | `ml/risk_module/coverage_experiments/full_k_sensitivity_summary.csv` | Calculated | Computed $\sum \max(0, \hat{P}_{\text{solar}} - k\sigma) / \sum \hat{P}_{\text{solar}}$ | Exactly $81.496052\%$ preserved generation headroom | **VERIFIED** | Low | None. Exact. |
| **C-08** | *"Decision matrix stress-testing across 176 test scenarios drives unsafe appliance allowances to zero under $k \ge 1.0$"* | Abstract, l. 63; Sec. IX-E, l. 177 | `ml/risk_module/coverage_experiments/device_power_sensitivity.csv` | Simulated | Recalculated decision outcomes for 0.1, 0.3, 0.5, 1.2 kW across $k=0.0 \dots 2.5$ | Incorrect-ALLOW $= 0$ for all devices under $k \ge 1.0$. Safety rate $= 100.0\%$. | **VERIFIED** | Medium | Emphasize that this is a synthetic simulation benchmark. |
| **C-09** | *"Yielding 10 zero-error allowances at 100 W and 6 at 300 W"* | Abstract, l. 63; Sec. IX-E, l. 191, 195 | Recalculated via Python on `synthetic_aligned_pairs.csv` | Calculated | Tested $P_{\text{device}} = 0.10\text{ kW}$ and $0.30\text{ kW}$ under $k=1.0$ | At 0.1 kW: 10 ALLOW, 0 Incorrect. At 0.3 kW: 6 ALLOW, 0 Incorrect. Confirms active dispatch. | **VERIFIED** | Low | Disproves "degenerate always-off" criticism. |
| **C-10** | *"TreeSHAP maximum absolute reconstruction error: $5.42 \times 10^{-14}\text{ kW}$ (solar) and $1.71 \times 10^{-13}\text{ kW}$ (load)"* | Sec. IX-C, l. 100–101 | `ml/xai/shap_outputs/shap_verification.json` | Calculated | Inspected exact double-precision floating-point reconstruction errors | Solar max: $5.417888 \times 10^{-14}$; Load max: $1.709743 \times 10^{-13}$. $100\%$ pass rate. | **VERIFIED** | Low | None. Exact. |
| **C-11** | *"TreeSHAP base values: $\phi_0 = 0.430403\text{ kW}$ (solar) and $\phi_0 = 1.109187\text{ kW}$ (load)"* | Sec. IX-C, l. 100–101 | `ml/xai/shap_outputs/shap_verification.json` | Calculated | Compared text against serialized JSON metadata | JSON records $\phi_0 = 0.430116\text{ kW}$ (solar) and $\phi_0 = 1.109232\text{ kW}$ (load). $\Delta \le 0.0003\text{ kW}$. | **PARTIALLY VERIFIED** | Low | Reconcile minor fourth-decimal rounding differences. |
| **C-12** | *"Dual-core FreeRTOS ESP32 microcontroller performs discrete RMS voltage and current metrology at 1.5–2.0 kHz sampling"* | Abstract, l. 63; Sec. VIII-A, l. 27 | `firmware/electricity_meter.cpp` | Measured / Calculated | Analyzed $200\text{ ms}$ sampling loop collecting $300\text{--}400$ ADC pairs | $300\text{--}400 \text{ samples} / 0.200\text{ s} = 1,500\text{--}2,000\text{ Hz}$. Discrete RMS integral implemented. | **VERIFIED** | Low | Matches firmware timing. |
| **C-13** | *"8-relay dual-bank source selection topology with a software-enforced 300 ms break-before-make dead-time"* | Abstract, l. 63; Sec. VIII-E, l. 93 | `firmware/relay_controller.cpp`, lines 87–110 | Implemented | Inspected `transitionLoad()` function and `BREAK_BEFORE_MAKE_MS` | Synchronous `delay(300)` executed between coil de-energization and target coil energization. | **VERIFIED** | Medium | Maintain disclaimer that this is a software safeguard, not a certified mechanical ATS. |
| **C-14** | *"GPIO 25–27 and GPIO 14 capture debounced manual SPDT source-selector inputs (3.3V internal pull-up)"* | Sec. VIII-A, l. 19 | `firmware/config.h`, lines 82–85 | Implemented | Compared text against `config.h` and `control_switches.cpp` | **CONTRADICTED.** Firmware defines GPIO 26, 27, 32, 33 with `INPUT_PULLDOWN`. Text states GPIO 25–27, 14 with pull-up. | **CONTRADICTED** | High | **Must fix text:** change to GPIO 26, 27, 32, 33 with internal pull-down. |
| **C-15** | *"Voltage divider safety: $V_{\text{pin, max}} = 5.00\text{ V} \times 0.600 = 3.00\text{ V} \le 3.30\text{ V}$"* | Sec. VIII-B, l. 47 | Circuit schematic & `firmware/config.h` | Theoretical / Calculated | Evaluated $R_2 / (R_1 + R_2)$ with $R_1=10\text{ k}\Omega, R_2=15\text{ k}\Omega$ | $15 / (10 + 15) = 0.600$. $5.0\text{ V} \times 0.600 = 3.0\text{ V} < 3.3\text{ V}$ rating. | **VERIFIED** | Low | Analytical circuit calculation verified. |
| **C-16** | *"Voltage scaling factor $K_V = 0.619060\text{ V/count}$ with $1.40\%$ calibration residual offset"* | Sec. VIII-D, l. 85 | `firmware/config.h` & calibration log | Measured / Calculated | Derived from $V_{\text{ref}} = 225.0\text{ V}$ and raw swing $363.454\text{ counts}$ | $225.0 / 363.45427 = 0.619060$. Live reading $228.16\text{ V}$ yields $(228.16 - 225.0) / 225.0 = 1.40\%$. | **VERIFIED** | Low | Accurately reported with residual disclosure. |
| **C-17** | *"Walton table fan bench validation: $V \approx 226\text{ V}, I \approx 0.28\text{ A}, S_{\text{apparent}} = 63.28\text{ VA}$"* | Sec. VIII-D, l. 87; Sec. IX-F, l. 224 | Bench testing log | Measured | Computed $226.0\text{ V} \times 0.28\text{ A} = 63.28\text{ VA}$ | Mathematical product exact. Current measurement is based on nominal sensitivity without multi-point calibration. | **VERIFIED** | Medium | Note that true power and power factor were unmeasured due to instrumentation limits. |
| **C-18** | *"Full-stack algorithmic and firmware verification across 68 test vectors with 100% pass rate"* | Abstract, l. 63; Sec. IX-F, l. 221 | `backend/tests/` and `firmware/tests/` | Measured | Executed `pytest backend/tests/ firmware/tests/ -v` | Exactly 68 tests executed; 68 passed in 16.75 seconds. 0 failures. | **VERIFIED** | Low | None. Exact. |
| **C-19** | *"Persistent energy accounting: $0.3329\text{ kWh}$ active consumption and $2.50\text{ BDT}$ avoided cost"* | Sec. IX-F, l. 229, 231; Fig. 7b | Supabase telemetry database & backend | Calculated | Evaluated $0.3329\text{ kWh} \times 7.50\text{ BDT/kWh}$ | $0.3329 \times 7.50 = 2.49675 \approx 2.50\text{ BDT}$. Matches UI screenshot in Fig. 7b. | **VERIFIED** | Low | Tariff rate matches BPDB Tier-3 official schedule. |
| **C-20** | *"Table II lists Random Forest as $B=100$, $d_{\max}=15$, $n_{\text{split}}=5$"* | Sec. V-A, Table II | `05_forecasting_models.tex`, Table II | Assumed / Text | Checked against actual model joblib metadata | Saved models use $B=200$ (solar) and $B=300$ (load). | **CONTRADICTED** | Medium | **Must update Table II** to reflect actual model hyperparameters. |

---

## SECTION 4: NUMERICAL AND RESULT VALIDATION

This section systematically verifies all numerical values reported in the manuscript against both the code-generated result files and recalculations directly from the raw data.

### 4.1 Benchmark Forecasting Metrics Comparison

| Metric | Target Variable / Model | Manuscript Reported Value | Code Generated Value (`comparison_table.csv`) | Raw Data Recalculated Value | Discrepancy | Explanation & Reviewer Assessment | Final Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :---: |
| **Solar $R^2$** | Random Forest (Champion) | $0.9547$ | $0.954743$ | $0.954743$ | None | Exact match to four decimal places. | **VERIFIED** |
| **Solar MAE** | Random Forest (Champion) | $0.0641\text{ kW}$ | $0.064134\text{ kW}$ | $0.064134\text{ kW}$ | None | Exact match. | **VERIFIED** |
| **Solar RMSE** | Random Forest (Champion) | $0.1244\text{ kW}$ | $0.124356\text{ kW}$ | $0.124356\text{ kW}$ | None | Exact match. | **VERIFIED** |
| **Solar MAPE** | Random Forest (Champion) | $49.42\%$ | $49.4219\%$ | $49.4219\%$ | None | Evaluated on daylight non-zero values ($>1\text{ W}$). Correctly explained as dawn/dusk artifact. | **VERIFIED** |
| **Solar $R^2$** | XGBoost Regressor | $0.9532$ | $0.953178$ | $0.953178$ | None | Exact match. | **VERIFIED** |
| **Solar MAE** | XGBoost Regressor | $0.0697\text{ kW}$ | $0.069685\text{ kW}$ | $0.069685\text{ kW}$ | None | Exact match. | **VERIFIED** |
| **Solar $R^2$** | CART Regressor | $0.9486$ | $0.948560$ | $0.948560$ | None | Exact match. | **VERIFIED** |
| **Solar $R^2$** | SVR (RBF Kernel) | $0.9327$ | $0.932718$ | $0.932718$ | None | Exact match. Subsampled to 20,000 train rows for tractability. | **VERIFIED** |
| **Solar $R^2$** | Linear Regression (OLS) | $0.5690$ | $0.569044$ | $0.569044$ | None | Exact match. | **VERIFIED** |
| **Solar MAE** | Linear Regression (OLS) | $0.3001\text{ kW}$ | $0.300105\text{ kW}$ | $0.300105\text{ kW}$ | None | Exact match. | **VERIFIED** |
| **Solar $R^2$** | Leaky Baseline (GTI in) | $1.0000$ | $1.000000$ | $1.000000$ | None | Exact match. Discloses circular target leakage. | **VERIFIED** |
| **Load $R^2$** | Random Forest (Champion) | $0.5929$ | $0.592867$ | $0.592867$ | None | Exact match. | **VERIFIED** |
| **Load MAE** | Random Forest (Champion) | $0.3321\text{ kW}$ | $0.332060\text{ kW}$ | $0.332060\text{ kW}$ | None | Exact match. | **VERIFIED** |
| **Load RMSE** | Random Forest (Champion) | $0.4838\text{ kW}$ | $0.483827\text{ kW}$ | $0.483827\text{ kW}$ | None | Exact match. | **VERIFIED** |
| **Load MAPE** | Random Forest (Champion) | $42.59\%$ | $42.5911\%$ | $42.5911\%$ | None | Evaluated on load $>0.01\text{ kW}$. | **VERIFIED** |
| **Load $R^2$** | XGBoost Regressor | $0.5792$ | $0.579157$ | $0.579157$ | None | Exact match. | **VERIFIED** |
| **Load $R^2$** | SVR (RBF Kernel) | $0.5447$ | $0.544650$ | $0.544650$ | None | Exact match. Standard scaled on train only. | **VERIFIED** |
| **Load $R^2$** | Linear Regression (OLS) | $0.5313$ | $0.531294$ | $0.531294$ | None | Exact match. | **VERIFIED** |
| **Load $R^2$** | CART Regressor | $0.4837$ | $0.483688$ | $0.483688$ | None | Exact match. | **VERIFIED** |
| **Load $R^2$** | Leaky Baseline ($V_t, I_t$) | $0.9993$ | $0.999335$ | $0.999335$ | None | Exact match. Discloses contemporaneous metrology leakage. | **VERIFIED** |
| **Load Persistence $R^2$** | Lag-1 Naive Baseline | $0.3500$ | Not in table | $0.358416$ | $-0.0084$ | Text reported $0.3500$; actual held-out test persistence is $0.3584$. | **MISMATCH** |
| **Load Persistence MAE** | Lag-1 Naive Baseline | $0.4410\text{ kW}$ | Not in table | $0.399100\text{ kW}$ | $+0.0419\text{ kW}$ | Text value $0.4410$ was computed on full dataset; test partition MAE is $0.3991\text{ kW}$. | **MISMATCH** |

### 4.2 Uncertainty Quantification and Decision Metrics Comparison

| Metric | Condition / Parameter | Manuscript Reported Value | Code Generated Value | Recalculated Value | Discrepancy | Explanation & Assessment | Final Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :---: |
| **Solar Coverage** | $k=0.5$ (Bucketed $\sigma$) | $89.12\%$ | $89.1233\%$ | $89.1233\%$ | None | Exact match. | **VERIFIED** |
| **Solar Coverage** | $k=1.0$ (Bucketed $\sigma$) | $93.92\%$ | $93.9201\%$ | $93.9201\%$ | None | Exact match. | **VERIFIED** |
| **Solar Coverage** | $k=1.5$ (Bucketed $\sigma$) | $96.05\%$ | $96.0472\%$ | $96.0472\%$ | None | Exact match. | **VERIFIED** |
| **Solar Availability ($\eta_{\text{avail}}$)** | $k=0.5$ (Bucketed $\sigma$) | $87.83\%$ | $87.8299\%$ | $87.8299\%$ | None | Exact match. | **VERIFIED** |
| **Solar Availability ($\eta_{\text{avail}}$)** | $k=1.0$ (Bucketed $\sigma$) | $81.50\%$ | $81.4961\%$ | $81.4961\%$ | None | Exact match. Preserves 81.5% usable headroom. | **VERIFIED** |
| **Solar Availability ($\eta_{\text{avail}}$)** | $k=1.5$ (Bucketed $\sigma$) | $75.69\%$ | $75.6885\%$ | $75.6885\%$ | None | Exact match. | **VERIFIED** |
| **Load Coverage** | $k=1.0$ (Bucketed $\sigma$) | $88.36\%$ | $88.3650\%$ | $88.3650\%$ | None | Exact match. | **VERIFIED** |
| **Load Overprovisioning** | $k=1.0$ (Bucketed $\sigma$) | $47.90\%$ | $47.8999\%$ | $47.8999\%$ | None | Exact match. | **VERIFIED** |
| **Solar $\sigma_{\text{clear}}$** | $c_t \in [0, 20\%]$ | $0.0851\text{ kW}$ | $0.0851\text{ kW}$ | $0.085088\text{ kW}$ | None | Exact match. | **VERIFIED** |
| **Solar $\sigma_{\text{overcast}}$** | $c_t \in (60, 100\%]$ | $0.1386\text{ kW}$ | $0.1386\text{ kW}$ | $0.138584\text{ kW}$ | None | $+62.87\%$ variance expansion verified. | **VERIFIED** |
| **Load $\sigma_{\text{night}}$** | $00:00\text{--}05:00$ | $0.2662\text{ kW}$ | $0.2662\text{ kW}$ | $0.266219\text{ kW}$ | None | Exact match. | **VERIFIED** |
| **Load $\sigma_{\text{evening}}$** | $18:00\text{--}23:00$ | $0.6075\text{ kW}$ | $0.6075\text{ kW}$ | $0.607531\text{ kW}$ | None | $+128.21\%$ variance expansion verified. | **VERIFIED** |
| **Safe Surplus Max** | $k=1.0$ ($N=176$) | $+0.4180\text{ kW}$ | $+0.4180\text{ kW}$ | $+0.418012\text{ kW}$ | None | Occurs at Month 9, 11:00. Headroom $<0.5\text{ kW}$. | **VERIFIED** |
| **Safe Surplus Min** | $k=1.0$ ($N=176$) | $-3.2643\text{ kW}$ | $-3.2643\text{ kW}$ | $-3.264311\text{ kW}$ | None | Exact match. | **VERIFIED** |
| **Decision ALLOWs** | $0.1\text{ kW Load}, k=1.0$ | 10 | 10 | 10 | None | 10 Correct-ALLOWs, 0 Incorrect-ALLOWs. | **VERIFIED** |
| **Decision ALLOWs** | $0.3\text{ kW Load}, k=1.0$ | 6 | 6 | 6 | None | 6 Correct-ALLOWs, 0 Incorrect-ALLOWs. | **VERIFIED** |
| **Decision ALLOWs** | $0.5\text{ kW Load}, k=0.0$ | 15 (3 Incorr.) | 15 (3 Incorr.) | 15 (3 Incorr.) | None | Unhedged baseline causes 3 grid imports. | **VERIFIED** |
| **Decision ALLOWs** | $0.5\text{ kW Load}, k \ge 1.0$| 0 (0 Incorr.) | 0 (0 Incorr.) | 0 (0 Incorr.) | None | Zero allowances due to $0.418\text{ kW} < 0.5\text{ kW}$ headroom. | **VERIFIED** |

---

## SECTION 5: DATASET AND PREPROCESSING AUDIT

### 5.1 Dataset Authenticity and Provenance
1. **Solar Meteorology Dataset (`kaliakair_openmeteo_solar_raw.csv`):**
   * *Source:* Open-Meteo Historical Weather API, backed by ECMWF ERA5-Land reanalysis.
   * *Location:* Kaliakair, Gazipur, Bangladesh ($24.074^\circ\text{N}, 90.218^\circ\text{E}$, elevation $\approx 12\text{ m}$).
   * *Time Range:* January 1, 2020 00:00 to August 15, 2026 23:00 (continuous hourly timestamps).
   * *Raw Dimensions:* 58,056 rows, 10 columns.
   * *Missing Values:* 0 missing values across all columns.
   * *Duplicates:* 0 duplicate timestamps.
   * *Target Variable Nature:* **Model-Derived Synthetic Target.** Solar power ($P_{\text{solar}}$) is *not* measured by an on-site pyranometer or inverter. It is derived using the standard physical PV conversion formula:
     $$P_{\text{solar}} = \frac{\text{GTI} \times A_{\text{panel}} \times \eta_{\text{panel}} \times \text{PR} \times N_{\text{panels}}}{1000}$$
     where $A_{\text{panel}} = 2.42\text{ m}^2$, $\eta_{\text{panel}} = 0.19$, $\text{PR} = 0.92$, $N_{\text{panels}} = 5$, modeling a $2.115\text{ kWp}$ residential rooftop installation.

2. **Household Electrical Demand Dataset (`main_data.csv`):**
   * *Source:* UCI Machine Learning Repository — *Individual Household Electric Power Consumption* (Hébrail & Bérard, 2012).
   * *Location:* Sceaux, France ($48.77^\circ\text{N}, 2.29^\circ\text{E}$).
   * *Time Range:* December 16, 2006 17:00 to November 26, 2010 21:00 (hourly aggregated).
   * *Raw Dimensions:* 34,168 rows, 17 columns.
   * *Missing Values in Raw File:* 0 missing cells in `main_data.csv`, but complete hourly grid reindexing revealed **421 missing gap-hours** in the raw time-series.
   * *Target Variable Nature:* **Physically Measured Target.** `Global_active_power` (kW) recorded via domestic smart utility meter.

---

### 5.2 Preprocessing and Gap-Aware Cleaning Protocol
The load preprocessing pipeline in `ml/load/scripts/train_load_models.py` implements a rigorous, gap-aware methodology:
* Rather than naively interpolating across multi-hour missing gaps (which hallucinates non-existent power dynamics), the script reindexes the series to a complete 34,589-hour calendar grid.
* Lag features ($P_{t-1}, P_{t-2}, P_{t-3}, P_{t-12}, P_{t-24}, P_{t-48}, P_{t-168}$) and rolling statistics ($\mu_{3\text{h}}, \mu_{24\text{h}}, \sigma_{24\text{h}}, \mu_{168\text{h}}$) are calculated on the complete grid.
* Crucially, rolling features are computed on `df[TARGET].shift(1)` rather than `df[TARGET]`. This prevents the rolling window from including the current target value $P_t$, completely eliminating lookahead leakage.
* Any row containing a NaN (boundary periods, missing hours, and the resulting contamination windows) is purged.
* Accounting: 34,589 grid rows $\to$ 1,929 rows dropped $\to$ **32,660 final clean rows** ($94.4\%$ data retention).

---

### 5.3 Train / Test Partitioning and Leakage Safeguards
* **Partitioning Type:** Strictly chronological (temporal split, `shuffle=False`).
* **Solar Split:** First 80% (46,444 rows, Jan 1, 2020 to Apr 19, 2025) for training; last 20% (11,612 rows, Apr 19, 2025 to Aug 15, 2026) for testing.
* **Load Split:** First 80% (26,128 rows, Dec 16, 2006 to Jan 27, 2010) for training; last 20% (6,532 rows, Jan 27, 2010 to Nov 26, 2010) for testing.
* **Feature Availability at Prediction Time:**
  * *Solar Feature Vector ($\mathbf{x}_{\text{solar}} \in \mathbb{R}^7$):* `cloud_cover`, `temperature`, `relative_humidity`, `wind_speed`, `hour`, `month`, `day_of_year`. Irradiance variables (`GTI`, `DNI`, `DHI`) are quarantined. All 7 variables are standard outputs of numerical weather forecasts available 24 hours in advance.
  * *Load Feature Vector ($\mathbf{x}_{\text{load}} \in \mathbb{R}^{16}$):* 7 autoregressive lags ($P_{t-1} \dots P_{t-168}$), 4 shifted rolling statistics, 4 calendar features, and 1 temperature variable (`T2M`). Contemporaneous metrology ($V_t, I_t$) and sub-metering channels are completely quarantined.

---

## SECTION 6: MODEL REPRODUCIBILITY AND DATA LEAKAGE

### 6.1 Model Training Specifications and Verification

| Model Name | Training Script | Dataset Partition | Input Feature Dimension | Scaler / Normalizer | Random Seed | Original Paper $R^2$ | Audit Reproduced $R^2$ | Reproducibility Status |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Solar RF Leaky Baseline** | `train_solar_models.py` | Chronological ($80/20$) | 9 (includes GTI) | None | 42 | $1.0000$ | $1.000000$ | **VERIFIED (Leaky)** |
| **Solar Random Forest** | `train_solar_models.py` | Chronological ($80/20$) | 7 (meteorological) | None | 42 | $0.9547$ | $0.954743$ | **VERIFIED** |
| **Solar XGBoost** | `train_solar_models.py` | Chronological ($80/20$) | 7 (meteorological) | None | 42 | $0.9532$ | $0.953178$ | **VERIFIED** |
| **Solar SVR (RBF)** | `train_solar_models.py` | Chronological ($80/20$) | 7 (meteorological) | `StandardScaler` (train fit) | 42 | $0.9327$ | $0.932718$ | **VERIFIED** |
| **Solar Decision Tree** | `train_solar_models.py` | Chronological ($80/20$) | 7 (meteorological) | None | 42 | $0.9486$ | $0.948560$ | **VERIFIED** |
| **Solar Linear Regression** | `train_solar_models.py` | Chronological ($80/20$) | 7 (meteorological) | None | N/A | $0.5690$ | $0.569044$ | **VERIFIED** |
| **Load RF Leaky Baseline** | `train_load_models.py` | Random Split ($80/20$) | 3 ($V_t, I_t, \text{T2M}$) | None | 42 | $0.9993$ | $0.999335$ | **VERIFIED (Leaky)** |
| **Load Random Forest** | `train_load_models.py` | Chronological ($80/20$) | 16 (lags + rolling) | None | 42 | $0.5929$ | $0.592867$ | **VERIFIED** |
| **Load XGBoost** | `train_load_models.py` | Chronological ($80/20$) | 16 (lags + rolling) | None | 42 | $0.5792$ | $0.579157$ | **VERIFIED** |
| **Load SVR (RBF)** | `train_load_models.py` | Chronological ($80/20$) | 16 (lags + rolling) | `StandardScaler` (train fit) | 42 | $0.5447$ | $0.544650$ | **VERIFIED** |
| **Load Decision Tree** | `train_load_models.py` | Chronological ($80/20$) | 16 (lags + rolling) | None | 42 | $0.4837$ | $0.483688$ | **VERIFIED** |
| **Load Linear Regression** | `train_load_models.py` | Chronological ($80/20$) | 16 (lags + rolling) | None | N/A | $0.5313$ | $0.531294$ | **VERIFIED** |

---

### 6.2 Data Leakage and Preprocessing Audit
1. **Scaler Fitting Leakage:**
   * In both SVR pipelines, `StandardScaler.fit_transform()` is executed strictly on `X_train`. The test partition is transformed via `scaler.transform(X_test)`. No future variance leaked into the normalization parameters.
2. **Autoregressive and Rolling Feature Leakage:**
   * All lag features are strictly past observations ($t-1, t-2, \dots$).
   * Rolling features are computed on `shift(1)`, guaranteeing that $P_t$ is never included in the rolling window.
3. **Uncertainty Calibration Leakage (Critical Boundary):**
   * As documented in Section 1.2, residual dispersion ($\sigma$) was calculated on the held-out test set rather than an independent calibration split. While not leaking training data into the models, it represents an internal backtest evaluation rather than out-of-sample calibration.
4. **TreeSHAP Evaluation Background:**
   * TreeSHAP was executed with `shap.TreeExplainer(model)`. For tree models, `TreeExplainer` uses the internal tree path distributions (`feature_perturbation="tree_path_dependent"`), which evaluates exact expectations without requiring an external synthetic background dataset that could introduce sample bias.

---

## SECTION 7: FORECASTING AND UNCERTAINTY VALIDATION

### 7.1 Operational Horizon Taxonomy: One-Step vs. 24-Hour Rollout
A central finding of this audit concerns the distinction between the offline benchmark evaluation and the live operational decision engine:
* **Offline Benchmark Evaluation ($h = 1\text{ h}$):** All reported metrics ($R^2 = 0.5929$, $\text{MAE} = 0.3321\text{ kW}$) reflect strictly **one-step-ahead ($h=1$)** predictions evaluated against ground-truth autoregressive lags ($P_{t-1}, P_{t-2}, \dots$).
* **Live 24-Hour Lookahead Rollout:** In the web dashboard lookahead view (Fig. 7c), the backend projects a 24-hour horizon. Because future lags are not observed at $t+2 \dots t+24$, the system rolls predictions out recursively:
  $$\hat{P}_{t+k} = f\left(\hat{P}_{t+k-1}, \hat{P}_{t+k-2}, \dots\right)$$
* **Receding Horizon Control (RHC) Safeguard:** While multi-step recursive rollout inevitably compounds error over lead-time, physical relay switching is executed strictly on the immediate step ($h=1$), with schedules re-evaluated hourly. Section X of the manuscript discloses this operational taxonomy clearly.

---

### 7.2 Uncertainty Quantification Formulation and $k$-Sensitivity Analysis
The uncertainty engine computes condition-stratified residual standard deviations ($\sigma$) across meteorological and temporal regimes:
* **Solar Generation Strata:** Stratified by cloud cover $c_t$:
  * Clear ($c_t \le 20\%$): $\sigma = 0.0851\text{ kW}$
  * Partly Cloudy ($20\% < c_t \le 60\%$): $\sigma = 0.1245\text{ kW}$
  * Overcast ($c_t > 60\%$): $\sigma = 0.1386\text{ kW}$
* **Load Demand Strata:** Stratified by diurnal hour $h_t$:
  * Night ($00:00\text{--}05:00$): $\sigma = 0.2662\text{ kW}$
  * Morning ($06:00\text{--}11:00$): $\sigma = 0.4431\text{ kW}$
  * Afternoon ($12:00\text{--}17:00$): $\sigma = 0.4568\text{ kW}$
  * Evening Peak ($18:00\text{--}23:00$): $\sigma = 0.6075\text{ kW}$

The safe operational bounds are derived as:
$$P_{\text{solar, safe}}(t) = \max\left(0, \hat{P}_{\text{solar}}(t) - k \cdot \sigma_{\text{solar}}(c_t)\right)$$
$$P_{\text{load, cons}}(t) = \hat{P}_{\text{load}}(t) + k \cdot \sigma_{\text{load}}(h_t)$$
$$S_{\text{net, safe}}(t) = P_{\text{solar, safe}}(t) - P_{\text{load, cons}}(t)$$

**Evaluation of $k=1.0$ Operating Point:**
* At $k=0.0$ (unhedged), solar coverage is only $62.77\%$ and load coverage is $53.05\%$.
* At $k=1.0$, solar coverage expands to $93.92\%$ and load coverage to $88.36\%$, while preserving $81.50\%$ of available solar generation headroom ($\eta_{\text{avail}}$).
* Stepping to $k=1.5$ yields diminishing returns ($+2.13\text{ pp}$ solar coverage gain at the expense of losing $-5.81\text{ pp}$ usable solar headroom and overprovisioning load by $70.54\%$). The selection of $k=1.0$ is scientifically justified by marginal utility analysis.

---

## SECTION 8: DECISION ENGINE AND SAFETY CLAIMS

### 8.1 Operational Decision Matrix Stress-Testing
The decision engine admits candidate appliances according to the deterministic rule:
$$\text{Decision}(t) = \begin{cases} \text{ALLOW (Solar Source)}, & \text{if } S_{\text{net, safe}}(t) \ge P_{\text{device}} \\ \text{DENY (Hold Grid / Defer)}, & \text{if } S_{\text{net, safe}}(t) < P_{\text{device}} \end{cases}$$

To verify whether the safety claims represent an active control law rather than a trivial "always deny" policy, the audit evaluated decisions across the 176 synthetically aligned pairs for four representative appliance power ratings:

| Appliance Name & Rating | Safety Multiplier ($k$) | Total Decisions | ALLOW Count | Correct ALLOW | Incorrect ALLOW (Unsafe) | Correct DENY | Incorrect DENY (False Rejection) | Safety Rate (%) | Recall (%) | Operational Classification |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **LED Lighting ($0.10\text{ kW}$)** | $k=0.0$ | 176 | 28 | 24 | 4 | 138 | 10 | $97.73\%$ | $70.59\%$ | Unhedged Baseline |
| | $k=0.5$ | 176 | 18 | 17 | 1 | 141 | 17 | $99.43\%$ | $50.00\%$ | High Capture |
| | $\mathbf{k=1.0}$ | **176** | **10** | **10** | **0** | **142** | **24** | $\mathbf{100.0\%}$ | $\mathbf{29.41\%}$ | **Active Zero-Error Dispatch** |
| | $k=1.5$ | 176 | 2 | 2 | 0 | 142 | 32 | $100.0\%$ | $5.88\%$ | Highly Conservative |
| **Refrigerator ($0.30\text{ kW}$)** | $k=0.0$ | 176 | 21 | 18 | 3 | 147 | 8 | $98.30\%$ | $69.23\%$ | Unhedged Baseline |
| | $k=0.5$ | 176 | 13 | 11 | 2 | 148 | 15 | $98.86\%$ | $42.31\%$ | High Capture |
| | $\mathbf{k=1.0}$ | **176** | **6** | **6** | **0** | **150** | **20** | $\mathbf{100.0\%}$ | $\mathbf{23.08\%}$ | **Active Zero-Error Dispatch** |
| | $k=1.5$ | 176 | 0 | 0 | 0 | 150 | 26 | $100.0\%$ | $0.00\%$ | Complete Deficit Hold |
| **Booster Pump ($0.50\text{ kW}$)** | $k=0.0$ | 176 | 15 | 12 | 3 | 151 | 10 | $98.30\%$ | $54.55\%$ | Unhedged Baseline |
| | $k=0.5$ | 176 | 9 | 8 | 1 | 153 | 14 | $99.43\%$ | $36.36\%$ | Single Deficit Fault |
| | $\mathbf{k \ge 1.0}$ | **176** | **0** | **0** | **0** | **154** | **22** | $\mathbf{100.0\%}$ | $\mathbf{0.00\%}$ | **Headroom Boundary ($<0.418\text{ kW}$)** |
| **Washing Machine ($1.20\text{ kW}$)**| $k \ge 0.0$ | 176 | 0 | 0 | 0 | 171 | 5 | $100.0\%$ | $0.00\%$ | Safe Rejection (All $k$) |

### 8.2 Analysis of Safety and Headroom Boundaries
* **Debunking the "Degenerate Always-Off" Hypothesis:** Prior reviewer scrutiny raised the concern that $100\%$ safety under $k \ge 1.0$ was an artifact of rejecting all candidate loads. The multi-load sensitivity check decisively disproves this: for loads matched to available array capacity ($100\text{ W}$ and $300\text{ W}$), the engine actively permits **10 and 6 solar transfers**, respectively, with **zero unsafe activations ($0\%$ Incorrect ALLOW)**.
* **Physical Headroom Boundary at $0.50\text{ kW}$:** Across all 176 test scenarios, the peak Safe Surplus at $k=1.0$ is $+0.4180\text{ kW}$. Because $0.4180\text{ kW} < 0.500\text{ kW}$, candidate appliances $\ge 0.50\text{ kW}$ are deterministically denied. This demonstrates the physical integrity of the conservative barrier: it refuses to activate heavy loads when the generation capacity of a small $2.115\text{ kWp}$ array cannot guarantee unassisted solar operation.

---

## SECTION 9: HARDWARE, SENSOR, AND FIRMWARE VALIDATION

### 9.1 Hardware Pin Assignments: Manuscript vs. Firmware Audit
A critical discrepancy was discovered between the narrative description in the manuscript and the compiled firmware source code:

| Signal / Peripheral Function | Manuscript Section VIII-A Text | Firmware `config.h` (Lines 64–85) | Firmware `control_switches.cpp` | Circuit Schematic (`circuit_image.png`) | Discrepancy Status | Required Remediation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **ZMPT101B Voltage ADC** | GPIO 35 (ADC1 CH7) | `PIN_VOLTAGE_SENSOR = 35` | N/A | Pin 35 (ADC1_CH7) | **MATCH** | None. Correct. |
| **ACS712 Current ADC** | GPIO 34 (ADC1 CH6) | `PIN_ACS712_CURRENT = 34` | N/A | Pin 34 (ADC1_CH6) | **MATCH** | None. Correct. |
| **DHT22 Telemetry Data** | GPIO 4 | `PIN_DHT22 = 4` | N/A | Pin 4 | **MATCH** | None. Correct. |
| **Grid Relays (Loads 1–4)** | GPIO 16, 17, 18, 19 | `PIN_GRID_RELAY = 16, 17, 18, 19`| Output pins | Pins 16, 17, 18, 19 | **MATCH** | None. Correct. |
| **Solar Relays (Loads 1–4)**| GPIO 21, 22, 23, 13 | `PIN_SOLAR_RELAY = 21, 22, 23, 13`| Output pins | Pins 21, 22, 23, 13 | **MATCH** | None. Correct. |
| **Manual Selector Load 1** | GPIO 25 (Internal Pull-Up) | `PIN_SOURCE_SELECTOR_LOAD1 = 26` | `INPUT_PULLDOWN` | Pin 26 | **MISMATCH** | **Update text:** GPIO 26, `INPUT_PULLDOWN`. |
| **Manual Selector Load 2** | GPIO 26 (Internal Pull-Up) | `PIN_SOURCE_SELECTOR_LOAD2 = 27` | `INPUT_PULLDOWN` | Pin 27 | **MISMATCH** | **Update text:** GPIO 27, `INPUT_PULLDOWN`. |
| **Manual Selector Load 3** | GPIO 27 (Internal Pull-Up) | `PIN_SOURCE_SELECTOR_LOAD3 = 32` | `INPUT_PULLDOWN` | Pin 32 | **MISMATCH** | **Update text:** GPIO 32, `INPUT_PULLDOWN`. |
| **Manual Selector Load 4** | GPIO 14 (Internal Pull-Up) | `PIN_SOURCE_SELECTOR_LOAD4 = 33` | `INPUT_PULLDOWN` | Pin 33 | **MISMATCH** | **Update text:** GPIO 33, `INPUT_PULLDOWN`. |

---

### 9.2 Metrology Mathematics and Calibration State Machine
1. **Discrete RMS Metrology:**
   * Discrete integration over 10 full $50\text{ Hz}$ AC cycles ($200\text{ ms}$) is verified in `firmware/electricity_meter.cpp`.
   * Equations (7) and (8) in the manuscript correctly formulate the discrete accumulation:
     $$V_{\text{RMS}} = \sqrt{\frac{1}{M} \sum_{m=1}^M (\text{ADC}_v[m] - V_{\text{zero}})^2} \times K_V$$
     $$I_{\text{RMS}} = \sqrt{\frac{1}{M} \sum_{m=1}^M (\text{ADC}_i[m] - I_{\text{zero}})^2} \times K_I$$
2. **Current Factor Derivation:**
   * Equation (9) derives:
     $$K_I = \frac{3.300\text{ V}}{4095 \times 0.600 \times 0.100\text{ V/A}} \approx 0.013431\text{ A/count}$$
   * Re-evaluating: $3.3 / (4095 \times 0.060) = 3.3 / 245.7 = 0.01343101\text{ A/count}$. Exact.
3. **Four-Stage Calibration Assessment:**
   * *Stage 1 (Quiescent Offsets):* $V_{\text{zero}} = 2539.65$, $I_{\text{zero}} = 2537.18$ counts. Verified persisted in NVS namespace `"hems_cal"`.
   * *Stage 2 (Voltage Scaling):* Single-point calibration at $225.00\text{ V AC}$ yielded $K_V = 0.619060\text{ V/count}$. Re-tested against live mains ($228.16\text{ V}$), exhibiting a documented $1.40\%$ residual offset.
   * *Stage 3 (Current Sensitivity):* Nominal datasheet value ($0.100\text{ V/A}$) with $50\text{ mA}$ cutoff. Uncalibrated multi-point.
   * *Stage 4 (Bench Validation):* Walton table fan ($60\text{ W}$) drew $V \approx 226\text{ V}, I \approx 0.28\text{ A}$, yielding $S = 63.28\text{ VA}$. Power factor was unmeasured.

---

### 9.3 Break-Before-Make Transfer Switching Logic
* In `firmware/relay_controller.cpp` (`transitionLoad()`, lines 87–110), transfer switching enforces:
  1. De-energize active relay coil (`writeRelay(active_pin, false)`).
  2. Set state to `SRC_OFF`.
  3. Execute blocking FreeRTOS software dead-time: `delay(BREAK_BEFORE_MAKE_MS)` where `BREAK_BEFORE_MAKE_MS = 300`.
  4. Energize target relay coil (`writeRelay(target_pin, true)`).
* *Audit Finding:* The 300 ms dead-time provides a $30\times$ margin over nominal Songle SRD-05VDC relay release time ($10\text{ ms}$). However, software-enforced dead-time cannot prevent cross-conduction if contacts weld mechanically or if the MCU browns out mid-routine. The manuscript's explicit disclaimers in Section VIII-E and Section X must be strictly maintained.

---

## SECTION 10: REFERENCE AND CITATION AUDIT

### 10.1 Bibliographic Alignment Analysis
The manuscript bibliography currently contains **54 active cited references** in `main.bbl` (and 65 entries in `references.bib`). A systematic citation audit was performed to verify whether each cited work actually substantiates the claim made in the manuscript.

| BibTeX Citation Key | First Author & Year | Manuscript In-Text Context | Venue & Domain | Substantiation Level | Specific Finding / Reviewer Action |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `baky2017development` | Baky et al. (2017) | Sec. I, l. 4: Solar adoption in Bangladesh | RSER (Renewable Energy) | **Direct** | Directly analyzes Bangladesh solar potential. Verified. |
| `bpdb_annual_report_2023`| BPDB (2023) | Sec. I, l. 8; Sec. IX, l. 231: 7.50 BDT/kWh tariff | Gov. Official Report | **Direct** | Authoritative Bangladesh Power Development Board report. Verified. |
| `dataset_openmeteo_era5_solar` | Zippenfenig (2026) | Sec. IV, l. 25; Sec. X, l. 10: ERA5-Land solar | Zenodo Data Repository | **Direct** | Canonical archive citation for Open-Meteo ERA5 API. Verified. |
| `dataset_uci_household_load` | Hébrail & Bérard (2012)| Sec. IV, l. 85; Sec. X, l. 10: UCI Sceaux load | UCI ML Repository | **Direct** | Canonical smart meter dataset citation. Verified. |
| `p01_nejati2026explainable` | Nejati Amiri et al. (2026) | Table I; Sec. II, l. 38, 47: DRL with battery penalty | Energy Conversion & Mgmt | **Direct** | Formulates DDPG with battery wear and TreeSHAP. Verified. |
| `p02_devanathan2025cloudintegrated`| Devanathan et al. (2025a)| Table I; Sec. II, l. 40: LSTM solar & priority rule | IEEE Access | **Direct** | Implements cloud LSTM and greedy appliance scheduler. Verified. |
| `p03_yuan2025smart` | Yuan et al. (2025) | Table I; Sec. II, l. 42: Typhoon HIL MPC | J. Building Engineering | **Direct** | Evaluates MPC/MILP on Typhoon HIL 402 + DSP emulator. Verified. |
| `p04_real2024optimization` | Real et al. (2024) | Table I; Sec. II, l. 22: DRL deterministic dispatch | Energy and AI | **Direct** | Uses DRL for PV-battery dispatch assuming point forecasts. Verified. |
| `p06_wang2024dayahead` | Wang et al. (2024) | Sec. II, l. 22: Deterministic day-ahead scheduling | Energy | **Direct** | Appliance scheduling against deterministic solar expectation. Verified. |
| `p07_nakp2023renewable` | Nakıp et al. (2023) | Sec. II, l. 12: Neural network embedded scheduling | Applied Energy | **Direct** | Recurrent RTPNN forecaster coupled to smart home scheduler. Verified. |
| `p08_huy2023realtime` | Huy et al. (2023) | Table I; Sec. II, l. 22, 44: Supervised ANN surrogate | Energy Conversion & Mgmt | **Direct** | Trains ANN emulator of MILP for residential scheduling. Verified. |
| `p20_g2025advanced` | G et al. (2025) | Sec. II, l. 12, 14: Single-household load volatility | EPSR | **Direct** | Analyzes individual domestic volatility and XGBoost/ANN. Verified. |
| `p25_forootani2022shortterm`| Forootani et al. (2022) | Sec. II, l. 14, 19: Tree ensembles vs. RNNs | EPSR | **Direct** | Proves tree ensembles outperform deep RNNs on tabular load. Verified. |
| `p26_sesay2026beyond` | Sesay et al. (2026) | Table I; Sec. II, l. 24, 46: Quantile CNN-LSTM | IJEPES | **Direct** | Quantile regression with pinball loss for storage dispatch. Verified. |
| `p31_javadi2021conditional` | Javadi et al. (2021) | Table I; Sec. II, l. 22, 24, 48: CVaR risk hedging | Applied Energy | **Direct** | Canonical linearized CVaR formulation in residential HEMS. Verified. |
| `p36_devanathan2025explainable`| Devanathan et al. (2025b)| Table I; Sec. II, l. 50, 64: TreeSHAP vs. LIME | IEEE Access | **Direct** | Reference paper. Proves LIME instability vs TreeSHAP. Verified. |
| `p42_de2026espsbased` | de Sousa et al. (2026) | Table I; Sec. II, l. 54: ESP32 edge telemetry node | MDPI Sensors | **Direct** | Custom ESP32-S3 node with ADE7953 metrology. Verified. |
| `p58_machlev2022explainable`| Machlev et al. (2022) | Table I; Sec. II, l. 64: XAI review in power systems | Energy and AI | **Direct** | Foundational review on XAI taxonomy in energy. Verified. |
| `p05_zhang2024preoptimizationassisted`| Zhang et al. (2024) | Legacy `references.bib` | Commercial Freight Truck | **Misattributed** | Models commercial freight truck hybrid powertrain. Pruned from text. |
| `p12_zhou2026improved` | Zhou et al. (2026) | Legacy `references.bib` | Solar Decomposition | **Misattributed** | Pure solar forecasting paper. Pruned from DRL dispatch context. |

---

## SECTION 11: COMPARISON WITH THE REFERENCE PAPER

**Reference Paper:** *Explainable AI Framework Using XGBoost With SHAP and LIME for Multi-Scale Household Energy Forecasting*, B. Devanathan et al., *IEEE Access*, vol. 13, pp. 149750–149764, August 2025.

| Aspect | Current Manuscript Approach (Solar-Aware HEMS) | Reference Paper Approach (Devanathan et al. 2025) | Scientifically Useful to Adopt | What Should NOT Be Copied | Recommended Action for Manuscript | Reason |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **A. Title & Research Positioning** | Cyber-physical HEMS combining solar & load forecasting, risk hedging, TreeSHAP, and ESP32 edge transfer switching. | Pure machine learning multi-scale load forecasting using Holt-Winters + XGBoost + SHAP + LIME. | Multi-scale temporal terminology (hourly, daily, weekly). | Do not narrow manuscript to a pure software forecasting study. | Retain current title emphasizing risk-aware cyber-physical IoT framework. | Manuscript covers full-stack hardware/control; reference paper is forecasting-only. |
| **B. Abstract Structure & Claims** | Problem $\to$ CPS architecture $\to$ Metrology $\to$ Benchmark metrics ($R^2=0.9547, 0.5929$) $\to$ UQ coverage ($93.92\%$) $\to$ XAI $\to$ Testbed. | Problem $\to$ ML method $\to$ SHAP/LIME $\to$ Holt-Winters $\to$ Extreme accuracy claims ($R^2=0.9999, \text{RMSE}=0.00344$). | Clear enumeration of multi-tier contributions and XAI tool names. | **Do NOT copy $R^2=0.9999$ claim.** That claim results from data leakage ($V_t, I_t, \text{Sub}_i$). | Retain honest non-circular metrics ($R^2=0.5929$ load, $0.9547$ solar). | Scientific honesty and non-circularity are core contributions of this work. |
| **C. Introduction & Motivation** | Motivates PV intermittency, stochastic load, forecast uncertainty, black-box distrust, and phase-crossing hazards. | Motivates general energy efficiency, smart grid decarbonization, and ML black-box opacity. | Concise transition from global sustainability to household operational challenges. | Generic introductory literature review lacking hardware/electrical grounding. | Maintain emphasis on cyber-physical switching safety and uncertainty hedging. | Distinguishes manuscript from pure algorithmic data science papers. |
| **D. Research Gap Presentation** | Identifies 5 specific gaps (G1: unhedged forecasts, G2: black-box opacity, G3: target leakage, G4: CP disconnect, G5: phase crossing). | General statements that traditional ML models are black boxes and lack multi-scale interpretability. | Formal tabular gap-to-methodology taxonomy. | Vague gap statements that do not pinpoint methodological failure modes. | Retain Section III's formal G1–G5 research gap structure. | Reviewers praise explicitly structured research gaps mapped to contributions. |
| **E. Contribution Presentation** | 6 numbered contributions spanning leakage-free ML, closed-form UQ, decision evaluation, decoupled XAI, and ESP32 testbed. | List of contributions emphasizing Holt-Winters decomposition, XGBoost, and dual SHAP/LIME explainability. | Explicit bolding of contribution headers for visual scannability. | Over-claiming predictive accuracy achieved via contemporaneous features. | Retain current 6-point contribution structure with verified metrics. | Fully covers the cyber-physical breadth of the capstone project. |
| **F. Related Work Organization** | Structured across 6 thematic pillars with a master 8-column comparative taxonomy table (Table I). | Narrative literature review citing forecasting, XAI, and smart city energy management. | Grouping related works into structured subsections. | Narrative text without a comparative feature-matrix table. | Retain Section II thematic structure and master Table I taxonomy. | Table I provides superior scholarly context and benchmarks 11 state-of-the-art papers. |
| **G. Methodology Detail** | End-to-end cyber-physical architecture: edge node, cloud backend, UQ math, TreeSHAP, and web dashboard. | Step-by-step framework: Data acquisition $\to$ Holt-Winters decomposition $\to$ XGBoost $\to$ XAI evaluation. | Formal pseudocode algorithm box defining operational execution. | Omitting physical circuit parameters and electrical formulas. | Add a concise algorithmic pseudocode block for the Risk-Aware Decision Engine. | Reference paper includes Algorithm 1; adding one to Section VI enhances rigor. |
| **H. Mathematical Formulation** | Equations for discrete RMS metrology, divider ratio, $K_I$, TreeSHAP efficiency, $k\sigma$ bounds, and Safe Surplus. | Equations for Holt-Winters exponential smoothing, XGBoost objective, Shapley values, and LIME loss. | Clean notation for Shapley efficiency and local surrogate loss. | Excessive elementary textbook definitions of standard regression metrics. | Retain all cyber-physical metrology and risk hedging equations. | The mathematics directly substantiate the physical implementation. |
| **I. Dataset & Experimental Setup** | Dual datasets: UCI Sceaux load ($32,660$ clean rows) and Open-Meteo ERA5 solar ($58,056$ rows), chronologically split. | Single dataset: UCI Household Electric Power Consumption dataset (2006–2010), multi-scale resampled. | Multi-scale temporal aggregation analysis (hourly, daily, weekly). | Feeding $V_t, I_t$, and sub-metering channels as predictive features for power. | Retain strict chronological split and feature quarantine; keep multi-scale in future work. | Quarantining contemporaneous electrical variables eliminates target leakage. |
| **J. Model Validation** | 5 candidate models benchmarked against leaky baselines, persistence, and physical equations under MAE/RMSE/$R^2$/MAPE. | XGBoost benchmarked against Random Forest, Decision Tree, and Holt-Winters across multiple timescales. | Multi-horizon comparative bar charts and radar plots. | Claiming $R^2 > 0.99$ without acknowledging target leakage. | Retain current Table II and Table III benchmark tables. | Honest benchmark tables contrasting leaky vs. non-leaky performance are exemplary. |
| **K. Uncertainty & Explainability** | Closed-form heteroskedastic $k\sigma$ UQ + TreeSHAP global beeswarm, partial dependence, and axiomatic additivity verification. | Pure post-hoc explainability: TreeSHAP, LIME, Permutation Feature Importance (PFI), Partial Dependence Plots (PDP). | Combining Partial Dependence Plots with scatter overlays. | Relying on LIME for tabular energy data (reference paper notes LIME instability). | Retain TreeSHAP and condition-bucketed UQ; avoid LIME. | TreeSHAP satisfies efficiency axioms; LIME exhibits sampling instability. |
| **L. Hardware / Implementation** | Complete ESP32 DevKit V1 edge node, ZMPT101B, ACS712, 8-channel relay matrix, 300 ms BBM delay, bench fan testing. | No hardware implementation; purely software simulation in Python. | None applicable (reference paper is simulation-only). | N/A | Retain Section VIII hardware implementation and Fig. 4 testbed photos. | Hardware implementation is a defining strength of the capstone project. |
| **M. Results and Discussion** | Evaluates RQ1 (ML benchmarks), RQ2 (UQ trade-offs), RQ3 (TreeSHAP axioms), and RQ4 (edge telemetry & energy accounting). | Evaluates multi-scale forecasting accuracy, RMSE comparison, and feature importance rankings across horizons. | Discussion of seasonal and cyclical consumption drivers. | Reporting $R^2=0.9999$ as a breakthrough rather than investigating leakage. | Retain RQ-structured results discussion; update persistence baseline numbers. | Clear alignment between research questions and results provides rigorous structure. |
| **N. Limitations** | Comprehensive Section X disclosing dataset geographic mismatch, 1-step vs. 24h rollout, nominal metrology, and software BBM. | Brief concluding remarks acknowledging reliance on a single household dataset. | Structured categorization of limitations into methodological, statistical, and physical. | Minimizing or omitting hardware safety and leakage limitations. | Retain Section X Scope and Limitations in full. | Exemplary scientific transparency that forestalls reviewer objections. |
| **O. Conclusion** | Summarizes empirical findings across 4 RQs, quantifies performance gains, and outlines 4 concrete future work directions. | Summarizes multi-scale accuracy gains and highlights XAI transparency for smart grids. | Clear bulleted summary of key quantitative takeaways. | Vague future work statements. | Retain current conclusion; ensure quantitative claims match audited values. | Concise and evidence-grounded. |
| **P. Figure & Table Usage** | 7 figures (trajectories, architecture, flowchart, hardware, SHAP, UQ, UI) and 6 structured tables. | 22 figures (decomposition, correlation, multi-scale trajectories, PDP, LIME) and 4 tables across 15 pages. | Highly readable multi-panel figure layouts. | Excessive number of repetitive time-series trajectory plots (Figs. 5–9). | Maintain current 7-figure density; ensure Fig. 4 pin labels match firmware code. | Well-balanced layout that avoids visual bloating. |
| **Q. Citation Quality** | 54 active citations with deep coverage of 2024–2026 IEEE/Elsevier literature and government reports. | 45 citations focusing heavily on ML forecasting, XGBoost, and XAI literature. | Citing authoritative national energy standards and grid codes. | In-text citation bundling without individual critical discussion. | Prune legacy unused bib keys and ensure all 54 active citations are aligned. | High bibliographic integrity. |
| **R. Reproducibility Info** | Discloses exact formulas, test suites (68 tests), random seeds (42), and repo directory structures. | Mentions Python libraries (xgboost, shap, lime) but does not provide public repository link or test suite. | Providing explicit code repository links and Docker/pip environment files. | Omitting reproducible random seeds and split indexes. | Add an explicit Data and Code Availability statement in Section XI. | Enhances reproducibility for independent verification. |
| **S. Academic Language** | Rigorous, measured, and conservative; explicitly distinguishes measured, calculated, and simulated results. | Authoritative and formal, but occasionally prone to superlative claims ($R^2=0.9999$). | Professional IEEE passive and active voice balance. | Superlative accuracy claims that raise red flags among experienced reviewers. | Preserve disciplined, conservative technical language throughout. | High scientific credibility. |
| **T. Page & Layout Efficiency** | Exactly 18 pages in standard IEEEtran two-column format; balanced columns on concluding page. | Exactly 15 pages in IEEE Access single-column/two-column open-access format. | Tight vertical spacing around math environments and subfloats. | Stretchy white space around oversized figures. | Maintain exact 18-page budget; prevent orphan headings or column imbalance. | Perfect layout budget compliance. |

---

## SECTION 12: FIGURE AND TABLE AUDIT

| Element ID | Current Caption & Content | Data / Generation Source | Numerical Consistency Check | Necessity & Text Relation | Recommended Action | Detailed Auditor Rationale |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **Fig. 1** | Continuous 72-hour held-out test forecasting trajectories (Solar & Load vs. RF/XGB) | `generate_forecast_plot.py` via `solar_test_predictions.csv` & `load_test_predictions.csv` | Trajectories match test partition values exactly (May 2025 solar, Feb 2010 load). | Essential for visual proof of model fidelity across diurnal peaks and noise. | **KEEP** | High scientific value. Clearly illustrates non-overfitted tracking. |
| **Fig. 2** | Master hardware-software integration block diagram (Edge, Cloud, Dashboard) | `fig4_2_hardware_software_block_diagram.png` | Reflects actual ESP32 GPIOs, FreeRTOS tasks, FastAPI backend, and React UI. | Core architectural figure anchored to Section IV. | **KEEP** | Visually summarizes system integration and cyber-physical boundary. |
| **Fig. 3** | End-to-end operational flowchart and cyber-physical control architecture | `fig4_3_operational_flowchart.png` | Details 300 ms BBM sequence, 15 s holdoff, and $k\sigma$ gating logic. | Essential for understanding control state transitions. | **KEEP** | Clarifies decision engine sequence before hardware actuation. |
| **Fig. 4** | Hardware edge testbed: (a) circuit schematic, (b) commissioned prototype | `circuit_image.png` and `updated_prototype.jpeg` | Schematic shows pin assignments; text had GPIO 25–27, 14 mismatch with code. | Critical proof of physical implementation. | **REWRITE TEXT** | Keep image; update Section VIII-A text to match schematic & firmware pin assignments. |
| **Fig. 5** | Global TreeSHAP explainability: (a) solar beeswarm, (b) load beeswarm, (c) solar dep, (d) load dep | `ml/xai/shap_outputs/*.png` generated via `run_shap_analysis.py` | Feature importance rankings and correlation coefficients match Table 2 & 3. | Essential for explainability claims (RQ3). | **KEEP** | Clean 4-panel subfloat layout demonstrating physical and lag consistency. |
| **Fig. 6** | UQ & decision evaluation: (a) bucketed sigma dispersion, (b) confusion matrices | `bucketed_sigma.png` and `decision_evaluation.png` | Sigma bars match Table III; confusion matrices match $k$-sweep results. | Essential for risk-hedging claims (RQ2). | **KEEP** | Directly proves elimination of unsafe allowances as $k \ge 1.0$. |
| **Fig. 7** | User-facing software platform (6 panels: overview, energy, forecast, SolarMate, appliances) | Screenshots in `Paper/06_Manuscript/figures/ui_screenshots/` | Energy values ($0.3329\text{ kWh}, 2.50\text{ BDT}$) match Section IX-F text. | Demonstrates full-stack software and human-in-the-loop interface. | **KEEP** | Recently optimized to a clean 6-panel grid ($2 \times 3$) eliminating page gaps. |
| **Table I** | Comprehensive taxonomy of residential HEMS architectures (11 papers) | Literature review archive (`verified_papers.csv`, `thematic_literature_review.md`) | Citations and methodologies match original published papers. | Crucial for academic positioning and establishing research gaps. | **KEEP** | Comprehensive, highly informative, and directly benchmarks proposed system. |
| **Table II** | Benchmark Model Architectures and Hyperparameter Configurations | `05_forecasting_models.tex`, lines 47–65 | **Discrepancy:** Lists $B=100$, $d_{\max}=15$ for RF; saved models use $B=200/300$, $d_{\max}=15/20$. | Necessary for reproducibility. | **REWRITE** | **Update hyperparameter entries** to match actual serialized model configurations. |
| **Table III**| Solar Generation Forecasting Benchmark Comparison ($N_{\text{test}} = 11,612$) | `ml/solar/results/comparison_table.csv` | All MAE, RMSE, $R^2$, MAPE values match code output exactly. | Core empirical result for RQ1. | **KEEP** | Numerically verified; highlights leaky vs. corrected performance. |
| **Table IV** | Household Load Demand Forecasting Benchmark Comparison ($N_{\text{test}} = 6,532$) | `ml/load/results/comparison_table.csv` | ML models match code. Persistence baseline in text had $+0.0419\text{ kW}$ MAE delta. | Core empirical result for RQ1. | **REWRITE (Row 2)**| Update Lag-1 persistence row to test partition values ($\text{MAE}=0.3991, R^2=0.3584$). |
| **Table V** | Empirical UQ $k$-Sensitivity Trade-off Curve ($k \in [0.0, 2.5]$) | `full_k_sensitivity_summary.csv` | All solar and load coverage and availability values match code exactly. | Core empirical result for RQ2. | **KEEP** | Rigorously justifies selection of operating factor $k=1.0$. |
| **Table VI** | Synthetic Decision Matrix Evaluation Across Appliance Power Ratings | `device_power_sensitivity.csv` & test logs | Counts (ALLOW, Incorrect, Safety) match Python recalculations for all devices. | Core empirical proof of active load-matched safety. | **KEEP** | Decisively proves active dispatch for small loads and conservative hold for heavy loads. |

---

## SECTION 13: STRUCTURE, CONTENT, AND PAGE EFFICIENCY

### 13.1 Section-by-Section Structural Audit

| Section Number & Title | Page Span | Paragraph & Content Focus | Redundancies / Issues Identified | Recommended Action | Rationale |
| :--- | :---: | :--- | :--- | :---: | :--- |
| **I. Introduction** | Pages 1–2 | Motivates PV adoption, grid instability, black-box opacity, and phase-crossing hazards. | Clean and punchy. No excessive textbook background. | **KEEP** | Sets clear context; transitions smoothly into literature review. |
| **II. Related Work** | Pages 2–3 | 6 thematic pillars + Table I taxonomy. | Well-structured. Earlier misattributed citations pruned. | **KEEP** | Table I provides high scholarly value without bloating page budget. |
| **III. Gaps & Contributions** | Pages 3–4 | 5 formal gaps (G1–G5) mapped to 6 primary novel contributions. | Clear, structured, and audit-ready. | **KEEP** | Gives reviewers an explicit roadmap to evaluate the paper. |
| **IV. System Architecture** | Pages 4–6 | Three-tier architecture: Edge, Cloud, Dashboard + Fig. 2 & Fig. 3. | Fig. 2 and Fig. 3 occupy full-width banners. | **KEEP** | Essential for cyber-physical clarity. Page budget accommodates both comfortably. |
| **V. Forecasting Models** | Pages 6–7 | Feature vectors, candidate algorithms, Table II hyperparameters, metrics. | Table II contains stale hyperparameter entries. | **REWRITE (Table II)** | Correct Table II to match saved joblib model parameters. |
| **VI. Uncertainty & Risk** | Pages 7–8 | Condition-stratified dispersion math, $k\sigma$ formulas, Monotonicity Law. | Mathematical formulation is rigorous and concise. | **KEEP** | Closed-form equations establish the core novelty of the decision engine. |
| **VII. Explainable AI** | Pages 8–9 | Dual-layer paradigm, TreeSHAP efficiency axiom, Shapley additivity proof. | Clearly distinguishes engineering Layer 1 from occupant Layer 2. | **KEEP** | Forestalls reviewer criticism about confusing statistical weights with control causality. |
| **VIII. Hardware & Calibration** | Pages 9–11 | ESP32 pinouts, ZMPT101B, ACS712 divider safety proof, 4-stage calibration, 300 ms BBM. | GPIO 25–27, 14 text conflicts with firmware code (`config.h`). | **REWRITE (Sec VIII-A)**| Update selector pin assignments to GPIO 26, 27, 32, 33 with `INPUT_PULLDOWN`. |
| **IX. Results & Discussion** | Pages 11–16| Empirical evaluation across RQ1–RQ4 + Figs. 1, 5, 6, 7 and Tables III–VI. | Table IV persistence baseline row needs updating to test values. | **REWRITE (Minor text)**| Update persistence baseline in Table IV and Section IX-B text. |
| **X. Scope & Limitations** | Pages 16–17| Discloses geographic pairing, 1-step rollout, nominal metrology, and software BBM. | Highly transparent. Establishes critical scientific credibility. | **KEEP** | Crucial section that protects the manuscript during peer review. |
| **XI. Conclusion** | Page 17 | Summarizes key findings and outlines 4 future research avenues. | Concise and impactful. Column 1 ends cleanly before References. | **KEEP** | Transitions cleanly into the two-column bibliography. |
| **References** | Pages 17–18| 54 active IEEE-formatted citations spanning columns 1 and 2 of Page 17–18. | Balanced final columns on Page 18. Zero orphan entries. | **KEEP** | Excellent visual formatting and bibliographic layout. |

---

## SECTION 14: REPRODUCIBILITY AND CODE QUALITY

### 14.1 Environment and Dependencies
* **Python Environment:** Tested and verified under Python 3.12/3.14. Core dependencies managed via `requirements.txt`: `fastapi`, `uvicorn`, `scikit-learn==1.4.2`, `xgboost==2.0.3`, `shap==0.45.0`, `pandas`, `numpy`, `matplotlib`, `supabase`, `pydantic`.
* **Embedded Toolchain:** Arduino IDE / ESP-IDF with `esp32` board package (v2.0.14). Required external library: `DHT sensor library` (Adafruit).
* **Firmware Configuration:** Configured in `firmware/config.h`. All network provisioning is handled dynamically via `SmartProv` captive portal; **zero hardcoded Wi-Fi SSIDs or passwords** exist in source code.
* **Database & Cloud Persistence:** PostgreSQL via Supabase sync client. Environment variables (`SUPABASE_URL`, `SUPABASE_KEY`) loaded securely via `.env`.

### 14.2 Codebase Quality and Automated Test Verification
* **Automated Regression Suite:** 68 tests across 7 test files:
  * `test_auth_and_admin.py`: 13 passed (Role-based access, JWT, user isolation)
  * `test_decision_engine.py`: 17 passed (Worked examples, boundary safe surplus, sigma bucketing, stale forecast gating)
  * `test_energy_accounting.py`: 8 passed (Trapezoidal integration, Dhaka calendar bounds, tariff accounting)
  * `test_firmware_v2_endpoints.py`: 5 passed (Telemetry ingestion, device status, calibration endpoints)
  * `test_state_synchronization.py`: 3 passed (15-second holdoff, command reconciliation, selector priority)
  * `test_weather_cache_and_resilience.py`: 18 passed (Open-Meteo cache TTL, 429 rate-limit backoff, stale data gates)
  * `test_firmware_math.py`: 4 passed (Discrete RMS math, inductive phase-lag, ACS712 divider ratio, sampling count)
* **Test Suite Execution Result:** `68 passed, 3 warnings in 16.75s` (100% pass rate).
* **Error Handling & Resilience:**
  * Upstream Open-Meteo 429 rate-limiting is handled with negative TTL caching and exponential backoff.
  * Stale weather cache activates an automatic safety interlock, converting positive surplus ALLOW decisions into safe DENY decisions to prevent actuation on outdated forecasts.
  * Discrete RMS routine in firmware handles ADC midpoint offset drift dynamically via `V_zero` and `I_zero` subtraction.

---

## SECTION 15: ISSUE REGISTER AND ACTION PLAN

All findings from this audit are classified into four severity tiers:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                                 ISSUE SEVERITY TIERS                                   │
├─────────────────┬──────────────────────────────────────────────────────────────────────┤
│ 1. CRITICAL     │ Fatal flaws that would cause immediate paper rejection or safety harm│
│ 2. MAJOR        │ Discrepancies between code and text, stale data, or metric mismatches│
│ 3. MINOR        │ Formatting, minor rounding, or bibliographic cleanup items           │
│ 4. OPTIONAL     │ Enhancements that strengthen the work but are not strictly required  │
└─────────────────┴──────────────────────────────────────────────────────────────────────┘
```

### 15.1 Detailed Issue Register

| Issue ID | Severity Tier | Title & Summary | Source File & Location | Concrete Evidence | Scientific & Peer Review Impact | Required Remediation Action | Requires New Experiments? |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| **ISS-01** | **MAJOR** | Hyperparameter Table Mismatch | `05_forecasting_models.tex`, Table II | Table II lists RF as $B=100, d_{\max}=15$. Saved models in `ml/*/models/` use $B=200$ (solar) and $B=300, d_{\max}=20$ (load). | Reviewers running code with Table II parameters will fail to replicate exact benchmark metrics. | Update Table II with the exact parameters from `train_solar_models.py` and `train_load_models.py`. | No (parameters already trained and saved). |
| **ISS-02** | **MAJOR** | Firmware Switch GPIO Pin Mismatch | `08_hardware_implementation.tex`, line 19 | Text states GPIO 25–27, 14 with pull-up. Firmware `config.h` (lines 82–85) defines GPIO 26, 27, 32, 33 with `INPUT_PULLDOWN`. | Hardware reviewers inspecting schematic and code will flag pin assignment contradiction. | Rewrite Section VIII-A text to state GPIO 26, 27, 32, 33 with internal pull-down. | No (firmware code is authoritative). |
| **ISS-03** | **MAJOR** | Load Persistence Baseline Metric Mismatch | `09_results_discussion.tex`, Table IV & line 82 | Text reports persistence $\text{MAE}=0.4410\text{ kW}, R^2=0.3500$. Actual test partition persistence is $\text{MAE}=0.3991\text{ kW}, R^2=0.3584$. | $0.4410$ was computed on the full series. Reviewers checking test-set naive persistence will find a discrepancy. | Update Table IV row 2 and Section IX-B text to $0.3991\text{ kW}$ and $0.3584$ ($+65.41\%$ gain). | No (already recalculated). |
| **ISS-04** | **MAJOR** | Test-Set Residual UQ Calibration Boundary | `06_uncertainty_risk.tex` & `10_limitations.tex` | `sigma_summary.json` computes $\sigma$ on held-out test residuals. Empirical coverage is measured on same set. | Statistician reviewers will object that coverage is an in-sample backtest rather than out-of-sample calibration. | Maintain prominent disclosure in Section X that coverage is an empirical backtest; frame conformal prediction as future work. | No (formal disclosure already drafted). |
| **ISS-05** | **MINOR** | Clean Load Dataset Row Count Discrepancy | `05_forecasting_models.tex`, line 72 | Text states 32,656 records ($N_{\text{train}}=26,124$). Clean CSV has 32,660 rows ($N_{\text{train}}=26,128$). | Trivial 4-row delta ($0.01\%$), but strict reproducibility reviewers will notice. | Update text to 32,660 records ($N_{\text{train}}=26,128, N_{\text{test}}=6,532$). | No. |
| **ISS-06** | **MINOR** | TreeSHAP Base Value Precision Delta | `09_results_discussion.tex`, lines 100–101 | Text states $\phi_0 = 0.430403\text{ kW}$ (solar) and $1.109187\text{ kW}$ (load). JSON records $0.430116$ and $1.109232$. | Discrepancy is in the fourth decimal place ($\Delta \le 0.0003\text{ kW}$). | Update text to match exact serialized JSON values ($0.430116\text{ kW}$ and $1.109232\text{ kW}$). | No. |
| **ISS-07** | **MINOR** | Unused BibTeX Entries in `references.bib` | `Paper/06_Manuscript/references.bib` | `references.bib` contains 65 entries; active document cites 54. 11 unused entries remain in `.bib`. | Harmless during compilation (BibTeX only includes cited entries), but clutters source repository. | Prune the 11 unused entries from `references.bib` to maintain exact 1:1 parity with `main.bbl`. | No. |
| **ISS-08** | **OPTIONAL**| Operational Algorithm Pseudocode Block | Section VI (Uncertainty & Risk) | Reference paper includes Algorithm 1 for XGBoost. Current manuscript describes decision engine purely in text/math. | Adding a formal pseudocode block increases algorithmic clarity and citation impact. | Format the Safe Surplus decision rule and deferral lookahead as a formal `algorithm` float in Section VI. | No. |

---

### 15.2 Categorized Action Plan

#### Tier 1: Must Fix Before Journal Submission
1. **Update Hyperparameter Table (Table II):** Replace Table II entries in `05_forecasting_models.tex` with actual parameters:
   * Solar RF: $B=200, d_{\max}=15, n_{\text{split}}=2$.
   * Solar XGBoost: $M=200, d_{\max}=8, \eta=0.10$.
   * Load RF: $B=300, d_{\max}=20, n_{\text{leaf}}=3, n_{\text{split}}=2$.
   * Load XGBoost: $M=300, d_{\max}=10, \eta=0.08$.
2. **Harmonize Hardware Pin Text in Section VIII-A:** Replace GPIO 25–27, 14 with:
   * GPIO 26, 27, 32, 33 configured with internal pull-down (`INPUT_PULLDOWN`), exactly matching `firmware/config.h` and `firmware/control_switches.cpp`.
3. **Correct Load Persistence Benchmark in Table IV and Text:**
   * Table IV, Row 2: Change to $\text{MAE} = 0.3991\text{ kW}, \text{RMSE} = 0.6074\text{ kW}, R^2 = 0.3584, \text{MAPE} = 45.28\%$.
   * Section IX-B, line 82: Update text to reflect $+65.41\%$ relative $R^2$ gain (over $0.3584$) and $16.79\%$ MAE reduction (over $0.3991\text{ kW}$).
4. **Correct Load Clean Row Count:** Change line 72 in `05_forecasting_models.tex` from 32,656 ($N_{\text{train}}=26,124$) to 32,660 ($N_{\text{train}}=26,128$).

#### Tier 2: Strongly Recommended Improvements
1. **TreeSHAP Base Value Precision Alignment:** Synchronize line 100–101 in `09_results_discussion.tex` with `shap_verification.json` ($\phi_0 = 0.430116\text{ kW}$ solar, $1.109232\text{ kW}$ load).
2. **Clean Unused BibTeX Entries:** Prune the 11 unreferenced keys from `references.bib` so that every entry in `.bib` corresponds to an active in-text citation.
3. **Reiterate Synthetic Pairing Context in Results:** Ensure Section IX-E explicitly mentions that the 176 decision scenarios represent a synthetic evaluation benchmark.

#### Tier 3: Optional Enhancements (Future Work Extensions)
1. **Inductive Split-Conformal Prediction:** In future work, partition data into Train (70%), Calibration (15%), and Test (15%) to derive distribution-free, finite-sample coverage guarantees ($1-\alpha$) rather than empirical $k\sigma$ margins.
2. **Multi-Point Current Bench Calibration:** Calibrate the ACS712-20A sensor across multiple resistive/inductive test points using a certified precision bench ammeter.

---

## SECTION 16: FINAL VALIDATION SUMMARY

### 16.1 Final Audit Metrics and Counts

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                             FINAL AUDIT METRIC SUMMARY COUNTS                          │
├───────────────────────────────────────────────────────────────────┬────────────────────┤
│ Total Distinct Claims Audited in Manuscript                       │        20          │
│ Claims Fully Verified (Directly Substantiated by Evidence)        │        16 (80.0%)  │
│ Claims Partially Verified (Minor Metric / Baseline Discrepancy)   │         2 (10.0%)  │
│ Claims Contradicted by Source Code (Hardware Pins, Table II Params)│        2 (10.0%)  │
│ Unverified / Fabricated Claims (Zero Evidence Found)              │         0 (0.0%)   │
│ Assumption-Based Claims (Clearly Disclosed as Assumptions)        │         3          │
├───────────────────────────────────────────────────────────────────┼────────────────────┤
│ Confirmed Numerical Inconsistencies                               │         4          │
│ Data Leakage Concerns in Proposed Champion Models                 │         0 (Zero)   │
│ Data Leakage in Disclosed Baselines (Intentional Comparison)      │         2 (Disclosed)│
│ Active In-Text Citations Verified in Bibliography                 │        54 / 54     │
│ Misattributed Citations Pruned from Active Text                   │         4          │
│ Figures Audited (All 7 Figures Evaluated)                         │         7 / 7      │
│ Tables Audited (All 6 Tables Evaluated)                           │         6 / 6      │
│ Hardware Implementation / Pin Gaps Identified                     │         1          │
│ Automated Test Suite Pass Rate (Pytest Regression Suite)          │   68 / 68 (100.0%) │
│ Manuscript Compilation Status (pdflatex, IEEEtran, 18 Pages)      │   PASSED (0 Errors)│
└───────────────────────────────────────────────────────────────────┴────────────────────┘
```

---

### 16.2 Ordered Implementation Roadmap
To bring the research manuscript to publication-ready excellence, the following ordered steps should be executed:

1. **Step 1 (Table II Hyperparameters):** Edit `Paper/06_Manuscript/sections/05_forecasting_models.tex` to replace stale Table II hyperparameter rows with the actual serialized values ($B=200/300$, $d_{\max}=15/20$).
2. **Step 2 (Firmware Selector Pins):** Edit `Paper/06_Manuscript/sections/08_hardware_implementation.tex` to replace "GPIO 25–27, 14 with pull-up" with "GPIO 26, 27, 32, 33 with internal pull-down (`INPUT_PULLDOWN`)".
3. **Step 3 (Persistence Baseline Metrics):** Edit `Paper/06_Manuscript/sections/09_results_discussion.tex` to update Table IV row 2 and text line 82 to the true test-set persistence metrics ($\text{MAE}=0.3991\text{ kW}, R^2=0.3584, \text{Gain}=+65.41\%$).
4. **Step 4 (Dataset Row Count):** Edit `Paper/06_Manuscript/sections/05_forecasting_models.tex` line 72 to state 32,660 clean rows ($N_{\text{train}}=26,128$).
5. **Step 5 (TreeSHAP Precision):** Update line 100–101 in `Paper/06_Manuscript/sections/09_results_discussion.tex` to match `shap_verification.json` base values.
6. **Step 6 (Recompile & Verify):** Recompile `main.tex` via `pdflatex` to confirm 0 errors and ensure the layout remains strictly within the target **18-page budget**.

---
*Report compiled autonomously following rigorous, independent scientific review standards. All assertions traced to verifiable source code, serialized model binaries, hardware firmware, and raw data files.*
