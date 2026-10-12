# Master Project Evidence Index

This document establishes the authoritative index of all verified technical, empirical, and architectural evidence present in the Solar-Aware HEMS repository. Every factual claim made in future academic documentation and the final project report must trace directly to an Evidence ID defined in this index.

---

## Verification Status Definitions
- **`Direct Repository Evidence`**: Directly implemented and verifiable in repository source code, configuration files, or database schemas.
- **`Documentation Evidence`**: Authoritatively specified in repository master methodology, design specifications, or audit documentation.
- **`Generated Experiment Evidence`**: Produced by executed machine learning pipelines, uncertainty simulations, or empirical test suites with saved output artifacts.
- **`Requires Further Validation`**: Partially evidenced or planned feature requiring additional hardware measurements, physical calibration refinement, or live field trials.

---

## 1. Project Specifications & Methodology

| Evidence ID | Evidence Item | Original Repository Path | Evidence Type | What It Actually Supports | Verification Status |
|---|---|---|---|---|---|
| **EVID-DOC-01** | Project Master Context | [`PROJECT_MASTER_CONTEXT.md`](file:///home/shahriar-alom-masud/Capstone/capstone/PROJECT_MASTER_CONTEXT.md) | Documentation | Core research methodology, formulas, research questions, and explicit project boundaries | `Documentation Evidence` |
| **EVID-DOC-02** | Master Build Plan & Verification Gates | [`BUILD_PLAN.md`](file:///home/shahriar-alom-masud/Capstone/capstone/BUILD_PLAN.md) | Documentation | Step-by-step Phase 1–9 execution plan, directory targets, and gate criteria | `Documentation Evidence` |
| **EVID-DOC-03** | Agent Operational Rules | [`AGENTS.md`](file:///home/shahriar-alom-masud/Capstone/capstone/AGENTS.md) | Documentation | Strict no-hallucination rules, verification protocols, and execution boundaries | `Documentation Evidence` |
| **EVID-DOC-04** | Master Architecture & Dataflow | [`docs/audit/15_MASTER_SYSTEM_ARCHITECTURE_AND_DATAFLOW.md`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/audit/15_MASTER_SYSTEM_ARCHITECTURE_AND_DATAFLOW.md) | Architecture diagram | End-to-end dataflow across IoT hardware, backend, ML models, database, and frontend | `Documentation Evidence` |
| **EVID-DOC-05** | Limitations & Academic Disclosures | [`docs/audit/14_SYSTEM_LIMITATIONS_AND_ACADEMIC_DISCLOSURES.md`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/audit/14_SYSTEM_LIMITATIONS_AND_ACADEMIC_DISCLOSURES.md), [`paper_assets/limitations_and_disclosures.md`](file:///home/shahriar-alom-masud/Capstone/capstone/paper_assets/limitations_and_disclosures.md) | Documentation | 12 mandatory academic disclosures regarding non-co-located data, synthetic pairing, and calibration | `Documentation Evidence` |
| **EVID-DOC-06** | Master Verification Matrix | [`docs/audit/16_MASTER_EVIDENCE_INDEX_AND_VERIFICATION_MATRIX.md`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/audit/16_MASTER_EVIDENCE_INDEX_AND_VERIFICATION_MATRIX.md) | Documentation | System-wide verification audit across ML, system, and hardware layers | `Documentation Evidence` |

---

## 2. Dataset Evidence & Provenance

| Evidence ID | Evidence Item | Original Repository Path | Evidence Type | What It Actually Supports | Verification Status |
|---|---|---|---|---|---|
| **EVID-DATA-01** | Kaliakair Solar Irradiance Raw Data | [`Dataset/kaliakair_openmeteo_solar_raw.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/Dataset/kaliakair_openmeteo_solar_raw.csv) | Dataset metadata | 58,056 hourly rows (2020–2026) for Kaliakair, Bangladesh ($24.07^\circ\text{N}, 90.22^\circ\text{E}$) with 10 meteorological features | `Direct Repository Evidence` |
| **EVID-DATA-02** | UCI Household Electric Power + NASA Weather | [`Dataset/main_data.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/Dataset/main_data.csv) | Dataset metadata | 34,168 hourly rows (2006–2010) for Sceaux, France ($48.78^\circ\text{N}, 2.29^\circ\text{E}$) with 17 active power and weather features | `Direct Repository Evidence` |
| **EVID-DATA-03** | Data Provenance & Disjointness Audit | [`docs/DATA_PROVENANCE_REPORT.md`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/DATA_PROVENANCE_REPORT.md) | Documentation | Full provenance, geographical separation (~7,500 km), and temporal disjointness analysis | `Documentation Evidence` |
| **EVID-DATA-04** | Processed Clean Load Dataset | [`ml/load/data/load_processed_clean.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/load/data/load_processed_clean.csv) | Dataset artifact | Cleaned load dataset with engineered lag features ($lag\_1..168$) and rolling statistics | `Direct Repository Evidence` |
| **EVID-DATA-05** | Cleaned Solar Data | [`ml/solar/data/solar_processed_clean.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/solar/data/solar_processed_clean.csv) | Dataset artifact | Cleaned solar dataset with synthetic target and cyclical temporal features | `Direct Repository Evidence` |

---

## 3. Machine Learning Forecasting Models

| Evidence ID | Evidence Item | Original Repository Path | Evidence Type | What It Actually Supports | Verification Status |
|---|---|---|---|---|---|
| **EVID-ML-01** | Solar ML Comparison Table (JSON/CSV) | [`ml/solar/results/comparison_table.json`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/solar/results/comparison_table.json), [`comparison_table.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/solar/results/comparison_table.csv) | Experiment output | Verified performance metrics for 5 solar models (RF: $R^2=0.9547$, MAE=0.0641 kW; XGB: $R^2=0.9532$; DT: $R^2=0.9486$; SVR: $R^2=0.9327$; LinReg: $R^2=0.5690$) | `Generated Experiment Evidence` |
| **EVID-ML-02** | Load ML Comparison Table (JSON/CSV) | [`ml/load/results/comparison_table.json`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/load/results/comparison_table.json), [`comparison_table.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/load/results/comparison_table.csv) | Experiment output | Verified performance metrics for 5 load models (RF: $R^2=0.5929$, MAE=0.3321 kW; XGB: $R^2=0.5792$; SVR: $R^2=0.5447$; LinReg: $R^2=0.5313$; DT: $R^2=0.4837$) | `Generated Experiment Evidence` |
| **EVID-ML-03** | Solar Target Leakage Demonstration | [`ml/solar/results/metrics/rf_leaky_baseline_metrics.json`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/solar/results/metrics/rf_leaky_baseline_metrics.json) | Experiment output | Demonstrates artificial $R^2=1.0000$ when GTI/DNI are leaked, and verifies their removal in corrected models | `Generated Experiment Evidence` |
| **EVID-ML-04** | Load Target Leakage Demonstration | [`ml/load/results/metrics/rf_leaky_baseline_metrics.json`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/load/results/metrics/rf_leaky_baseline_metrics.json) | Experiment output | Demonstrates artificial $R^2=0.9993$ when same-hour sub-metering/intensity are leaked, and verifies removal | `Generated Experiment Evidence` |
| **EVID-ML-05** | Chronological 80/20 Train/Test Split | [`ml/solar/scripts/train_solar_models.py`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/solar/scripts/train_solar_models.py), [`ml/load/scripts/train_load_models.py`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/load/scripts/train_load_models.py) | ML code / artifact | Verification of strictly forward chronological splitting without random shuffling | `Direct Repository Evidence` |
| **EVID-ML-06** | Trained Model Weights (.joblib) | [`ml/solar/models/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/solar/models/), [`ml/load/models/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/load/models/) | ML artifact | Serialized model checkpoints for Random Forest, XGBoost, SVR, Decision Tree, Linear Regression | `Direct Repository Evidence` |
| **EVID-ML-07** | Target Leakage & Validity Audit | [`docs/audit/ml/02_TARGET_LEAKAGE_AND_TIME_SERIES_VALIDITY_REPORT.md`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/audit/ml/02_TARGET_LEAKAGE_AND_TIME_SERIES_VALIDITY_REPORT.md) | Documentation | Comprehensive audit proving elimination of lookahead bias and label leakage | `Documentation Evidence` |
| **EVID-ML-08** | Model Evaluation & Metrics Audit | [`docs/audit/ml/03_MODEL_EVALUATION_AND_METRICS_REPORT.md`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/audit/ml/03_MODEL_EVALUATION_AND_METRICS_REPORT.md) | Documentation | Deep-dive statistical comparison of MAE, RMSE, $R^2$, and MAPE across all algorithms | `Documentation Evidence` |

---

## 4. Risk & Uncertainty Quantification

| Evidence ID | Evidence Item | Original Repository Path | Evidence Type | What It Actually Supports | Verification Status |
|---|---|---|---|---|---|
| **EVID-RISK-01** | Multiplier $k$ Selection Rationale | [`ml/risk_module/coverage_experiments/k_selection.json`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/risk_module/coverage_experiments/k_selection.json) | Experiment output | Empirical selection of $k=1.0$ (solar coverage 93.9%, load coverage 88.4%, solar utilization 81.5%) | `Generated Experiment Evidence` |
| **EVID-RISK-02** | Residual $\sigma$ Summary & Disclosure | [`ml/risk_module/coverage_experiments/sigma_summary.json`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/risk_module/coverage_experiments/sigma_summary.json) | Experiment output | Global residuals ($\sigma_{\text{solar}} = 0.1225\text{ kW}$, $\sigma_{\text{load}} = 0.4831\text{ kW}$) and calibration disclosure | `Generated Experiment Evidence` |
| **EVID-RISK-03** | Bucketed vs. Global Uncertainty Analysis | [`ml/risk_module/coverage_experiments/k_sensitivity_combined.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/risk_module/coverage_experiments/k_sensitivity_combined.csv) | Experiment output | Empirical coverage comparison across $k \in \{0.5, 1.0, 1.5, 2.0, 2.5\}$ for global vs. bucketed $\sigma$ | `Generated Experiment Evidence` |
| **EVID-RISK-04** | Synthetic Decision Matrix Evaluation | [`ml/risk_module/coverage_experiments/synthetic_decision_matrix.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/risk_module/coverage_experiments/synthetic_decision_matrix.csv) | Experiment output | Evaluation on 176 synthetic pairs proving $100\%$ DENY at $k \ge 1.0$ due to compounded conservatism | `Generated Experiment Evidence` |
| **EVID-RISK-05** | Device Power Sensitivity Analysis | [`ml/risk_module/coverage_experiments/device_power_sensitivity.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/risk_module/coverage_experiments/device_power_sensitivity.csv) | Experiment output | Analysis showing 9 ALLOWs (8 correct, 1 incorrect) at $k=0.5$ for 0.5 kW device, 0 ALLOWs for 1.2 kW | `Generated Experiment Evidence` |
| **EVID-RISK-06** | Uncertainty & Risk Quantification Audit | [`docs/audit/ml/05_UNCERTAINTY_AND_RISK_QUANTIFICATION_REPORT.md`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/audit/ml/05_UNCERTAINTY_AND_RISK_QUANTIFICATION_REPORT.md) | Documentation | Theoretical framework, safety margin derivation, and empirical trade-off analysis | `Documentation Evidence` |

---

## 5. Explainable AI (XAI) Evidence

| Evidence ID | Evidence Item | Original Repository Path | Evidence Type | What It Actually Supports | Verification Status |
|---|---|---|---|---|---|
| **EVID-XAI-01** | SHAP Additive Reconstruction Verification | [`ml/xai/shap_outputs/shap_verification.json`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/xai/shap_outputs/shap_verification.json) | Experiment output | Exact TreeExplainer reconstruction verification (max error $< 1.71 \times 10^{-13}$) | `Generated Experiment Evidence` |
| **EVID-XAI-02** | Solar Feature Contributors Table | [`ml/xai/shap_outputs/solar_feature_contributors.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/xai/shap_outputs/solar_feature_contributors.csv) | Experiment output | Quantified mean absolute SHAP importance for solar predictors (`shortwave_radiation` dominant) | `Generated Experiment Evidence` |
| **EVID-XAI-03** | Load Feature Contributors Table | [`ml/xai/shap_outputs/load_feature_contributors.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/xai/shap_outputs/load_feature_contributors.csv) | Experiment output | Quantified mean absolute SHAP importance for load predictors (`lag_1` and `rolling_mean_24` dominant) | `Generated Experiment Evidence` |
| **EVID-XAI-04** | Global and Local SHAP Visualizations | [`ml/xai/shap_outputs/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/xai/shap_outputs/) (14 PNGs) | Visual artifacts | Beeswarm, summary bar, high/low waterfall, high/low force, and feature dependence plots | `Generated Experiment Evidence` |
| **EVID-XAI-05** | Explainable AI Audit Report | [`docs/audit/ml/04_EXPLAINABLE_AI_XAI_REPORT.md`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/audit/ml/04_EXPLAINABLE_AI_XAI_REPORT.md) | Documentation | In-depth audit of TreeExplainer implementation, mathematical fidelity, and human-facing UI translation | `Documentation Evidence` |

---

## 6. Embedded Firmware & IoT Hardware

| Evidence ID | Evidence Item | Original Repository Path | Evidence Type | What It Actually Supports | Verification Status |
|---|---|---|---|---|---|
| **EVID-HW-01** | Dual-Core FreeRTOS Firmware Implementation | [`firmware/firmware.ino`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/firmware.ino) | Firmware source | Core 1 priority 2 local control & sampling; Core 0 priority 1 non-blocking HTTPS networking | `Direct Repository Evidence` |
| **EVID-HW-02** | Dual-Bank 8-Relay Controller Driver | [`firmware/relay_controller.cpp`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/relay_controller.cpp), [`relay_controller.h`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/relay_controller.h) | Firmware source | Grid relays (GPIO 16, 17, 18, 19) and Solar relays (GPIO 21, 22, 23, 13) with active-LOW logic | `Direct Repository Evidence` |
| **EVID-HW-03** | Break-Before-Make Relay Interlock | [`firmware/relay_controller.cpp`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/relay_controller.cpp#L45-L65) | Firmware source | Hardware short-circuit protection via enforced 300 ms de-energization dead-time between coil state changes | `Direct Repository Evidence` |
| **EVID-HW-04** | Physical Switch Debouncing | [`firmware/control_switches.cpp`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/control_switches.cpp) | Firmware source | 40 ms software debounce on source selector toggle switches (GPIO 26, 27, 32, 33) | `Direct Repository Evidence` |
| **EVID-HW-05** | Energy Meter & Sensor Sampling Driver | [`firmware/electricity_meter.cpp`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/electricity_meter.cpp), [`electricity_meter.h`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/electricity_meter.h) | Firmware source | $1.5\text{–}2.0\text{ kHz}$ burst True-RMS AC voltage (ZMPT101B) and current (ACS712) sampling algorithms | `Direct Repository Evidence` |
| **EVID-HW-06** | NVS Flash Calibration Persistence | [`firmware/electricity_meter.cpp`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/electricity_meter.cpp#L30-L55) | Firmware source | Non-volatile flash persistence in `"hems_cal"` namespace surviving system reboots | `Direct Repository Evidence` |
| **EVID-HW-07** | SmartProv Captive Portal Wi-Fi Provisioning | [`firmware/firmware.ino`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/firmware.ino#L85-L120) | Firmware source | Dynamic Wi-Fi provisioning with zero hardcoded credentials and dynamic heap deallocation ($>184\text{ KB}$ freed) | `Direct Repository Evidence` |
| **EVID-HW-08** | Zero-Offset Stage 1 Calibration Record | [`firmware/README.md`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/README.md#L140-L160) | Measurement record | Measured quiescent ADC offsets ($V_{\text{zero}} = 2539.65\text{ counts}$, $I_{\text{zero}} = 2537.18\text{ counts}$) under auto-forced no-load | `Direct Repository Evidence` |
| **EVID-HW-09** | Voltage Scaling Stage 2 Calibration Record | [`firmware/README.md`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/README.md#L161-L180) | Measurement record | Calibrated voltage multiplier ($K_V = 0.619060$) vs. True-RMS DMM reference ($225.0\text{ V}$ ref, $1.40\%$ offset; $0.96\%$ cross-session delta) | `Direct Repository Evidence` |
| **EVID-HW-10** | Walton WTF9M3 Reference Load Record | [`firmware/README.md`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/README.md#L181-L200) | Measurement record | Bench validation with Walton WTF9M3 table fan ($60\text{W}$ rated, $226\text{V}$, $0.28\text{A}$, apparent power $S=63.28\text{ VA}$) | `Direct Repository Evidence` |
| **EVID-HW-11** | Hardware Schematics & Wiring | [`firmware/wiring_diagrams/circuit_image.svg`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/wiring_diagrams/circuit_image.svg) | Schematic vector | Complete schematic diagram of ESP32 GPIO assignments, relay banks, AC optocouplers, and sensor dividers | `Direct Repository Evidence` |
| **EVID-HW-12** | Firmware Math Unit Test Suite | [`firmware/tests/test_firmware_math.py`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/tests/test_firmware_math.py) | Unit test | Automated pytest suite validating voltage divider ratios, ADC quantization, and RMS math | `Generated Experiment Evidence` |

---

## 7. Backend Software & Decision Engine

| Evidence ID | Evidence Item | Original Repository Path | Evidence Type | What It Actually Supports | Verification Status |
|---|---|---|---|---|---|
| **EVID-BE-01** | Risk-Aware Decision Engine Algorithm | [`backend/app/services/decision_engine.py`](file:///home/shahriar-alom-masud/Capstone/capstone/backend/app/services/decision_engine.py) | Backend source | Implements safe surplus formula $P_{\text{safe}} = \max(0, \hat{P}_{\text{solar}} - k\sigma_{\text{solar}}) - (\hat{P}_{\text{load}} + k\sigma_{\text{load}})$ | `Direct Repository Evidence` |
| **EVID-BE-02** | 15-Second Anti-Overwrite Telemetry Buffer | [`backend/app/routers/ingest.py`](file:///home/shahriar-alom-masud/Capstone/capstone/backend/app/routers/ingest.py), [`backend/tests/test_state_synchronization.py`](file:///home/shahriar-alom-masud/Capstone/capstone/backend/tests/test_state_synchronization.py) | Backend source | Prevents race condition between cloud user commands and asynchronous ESP32 telemetry reports | `Direct Repository Evidence` |
| **EVID-BE-03** | Energy Accounting & Savings Model | [`backend/app/services/energy_accounting.py`](file:///home/shahriar-alom-masud/Capstone/capstone/backend/app/services/energy_accounting.py) | Backend source | Dhaka calendar day boundaries, 300s blackout gap capping, and conservative monetary savings $\min(E_{\text{load}}, E_{\text{solar}}) \times \text{৳}7.50$ | `Direct Repository Evidence` |
| **EVID-BE-04** | SolarMate AI Chatbot Service | [`backend/app/services/assistant.py`](file:///home/shahriar-alom-masud/Capstone/capstone/backend/app/services/assistant.py), [`assistant_tools.py`](file:///home/shahriar-alom-masud/Capstone/capstone/backend/app/services/assistant_tools.py) | Backend source | 10 read/query tools with strict separation: zero relay actuation tools and 2-step confirmation for solar profile edits | `Direct Repository Evidence` |
| **EVID-BE-05** | Database Schemas & Migrations | [`backend/scripts/create_tables.sql`](file:///home/shahriar-alom-masud/Capstone/capstone/backend/scripts/create_tables.sql), [`backend/scripts/migration_*.sql`](file:///home/shahriar-alom-masud/Capstone/capstone/backend/scripts/) | SQL scripts | PostgreSQL schemas for devices, telemetry, decisions, energy logs, calibration, users, and chat messages | `Direct Repository Evidence` |
| **EVID-BE-06** | Backend Integration Test Suite | [`backend/tests/integration_results.json`](file:///home/shahriar-alom-masud/Capstone/capstone/backend/tests/integration_results.json) | Test artifact | 42 passing test cases across decision engine, weather cache, auth, energy accounting, and assistant | `Generated Experiment Evidence` |

---

## 8. Frontend Dashboard & User Interface

| Evidence ID | Evidence Item | Original Repository Path | Evidence Type | What It Actually Supports | Verification Status |
|---|---|---|---|---|---|
| **EVID-FE-01** | React + Vite Frontend Application | [`frontend/src/App.tsx`](file:///home/shahriar-alom-masud/Capstone/capstone/frontend/src/App.tsx), [`frontend/package.json`](file:///home/shahriar-alom-masud/Capstone/capstone/frontend/package.json) | Frontend source | Complete single-page application built with React 19, TypeScript, TailwindCSS/Vanilla CSS, and Recharts | `Direct Repository Evidence` |
| **EVID-FE-02** | Data Honesty Badges Implementation | [`frontend/src/components/common/DataHonestyTag.tsx`](file:///home/shahriar-alom-masud/Capstone/capstone/frontend/src/components/common/DataHonestyTag.tsx) | Frontend source | 5 honesty badges displayed across UI identifying live vs. simulated data and non-co-located origins | `Direct Repository Evidence` |
| **EVID-FE-03** | Appliance Safety Checker & Recommendations | [`frontend/src/components/appliances/ApplianceSafetyChecker.tsx`](file:///home/shahriar-alom-masud/Capstone/capstone/frontend/src/components/appliances/ApplianceSafetyChecker.tsx), [`ScheduleRecommendations.tsx`](file:///home/shahriar-alom-masud/Capstone/capstone/frontend/src/components/appliances/ScheduleRecommendations.tsx) | Frontend source | User-facing interactive appliance approval checker and 24-hour ahead optimal scheduling window selector | `Direct Repository Evidence` |
| **EVID-FE-04** | Live Dashboard Screenshots | [`Screenshoots/`](file:///home/shahriar-alom-masud/Capstone/capstone/Screenshoots/) (20 UI images) | Visual artifacts | Comprehensive visual evidence of Overview, Forecast, Appliances, Energy Accounting, Insights/XAI, Settings, and Admin | `Direct Repository Evidence` |
| **EVID-FE-05** | Physical Prototype Photographs | [`Screenshoots/prototype_view_1.jpeg`](file:///home/shahriar-alom-masud/Capstone/capstone/Screenshoots/prototype_view_1.jpeg) to [`prototype_view_4.jpeg`](file:///home/shahriar-alom-masud/Capstone/capstone/Screenshoots/prototype_view_4.jpeg) | Visual artifacts | Photographic evidence of the physical ESP32 prototype hardware, relay wiring, and sensor integration | `Direct Repository Evidence` |

---

## 9. Academic Literature Extraction & Reference Corpus

| Evidence ID | Evidence Item | Original Repository Path | Evidence Type | What It Actually Supports | Verification Status |
|---|---|---|---|---|---|
| **EVID-LIT-01** | Structured Literature Extraction Database | [`Structured_Literature_Extraction_Table.xlsx`](file:///home/shahriar-alom-masud/Capstone/capstone/Structured_Literature_Extraction_Table.xlsx) | Literature corpus | In-depth tabular extraction of 58 peer-reviewed solar HEMS, XAI, and uncertainty papers | `Direct Repository Evidence` |
| **EVID-LIT-02** | Master Literature Inventory | [`Literature_Review_Master.xlsx`](file:///home/shahriar-alom-masud/Capstone/capstone/Literature_Review_Master.xlsx), [`Final_Recommended_Candidate_Inventory.xlsx`](file:///home/shahriar-alom-masud/Capstone/capstone/Final_Recommended_Candidate_Inventory.xlsx) | Literature corpus | Complete inventory of candidate papers, thematic classifications, and citation metadata | `Direct Repository Evidence` |
| **EVID-LIT-03** | Verified BibTeX Bibliography | [`Project_Report/references/literature.bib`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/references/literature.bib) | BibTeX database | 58 verified BibTeX entries formatted for IEEE citation style | `Direct Repository Evidence` |
| **EVID-LIT-04** | Crossref DOI Verification Log | [`Project_Report/references/DOI_VERIFICATION_LOG.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/references/DOI_VERIFICATION_LOG.csv), [`reference_audit.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/references/reference_audit.md) | Audit artifact | 100% verified DOI resolution log confirming authentic peer-reviewed publication status | `Direct Repository Evidence` |
