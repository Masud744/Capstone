# Proposed Thematic Literature Review Structure & Publication Table Plan

> **Precedence Notice:** This document is governed by `SOLAR_HEMS_ACADEMIC_WRITING_MASTER.md`. If any conflict exists, the master writing skill takes absolute precedence.

**Target Delivery:** Capstone Thesis Chapter 2 (Background Study / Literature Review) & Academic Research Paper Related Work

---

## 1. Proposed Thematic Chapter Structure (Chapter 2)

The literature review is structured into six technical themes leading directly to the Triad Convergence Research Gap:

- **Section 2.1 — Home Energy Management Systems & Appliance Scheduling Paradigms:** Mathematical optimization (MILP, MINLP) vs Deep Reinforcement Learning (DRL) vs Rule-based heuristics; computational complexity, real-time feasibility, and cold-start user constraints.
- **Section 2.2 — Solar Photovoltaic Generation Forecasting & Meteorological Ingestion:** Deterministic physical conversion vs machine learning regression (RF, XGBoost, SVR, LSTM); weather API forecast products vs reanalysis data; prevention of target circularity and data leakage.
- **Section 2.3 — Residential Electrical Load Forecasting & Lag Feature Engineering:** High-volatility residential demand, occupant behavior stochasticity, sub-metering hierarchies, gradient boosting vs deep recurrent networks, and multi-step recursive forecasting limitations.
- **Section 2.4 — Forecast Uncertainty Quantification (UQ) & Risk-Aware Decision Formulations:** Fallacy of point forecasting; Pinball loss quantile regression, Adaptive Conformal Prediction, Conditional Value-at-Risk (CVaR), and empirical coverage trade-off modeling.
- **Section 2.5 — Explainable Artificial Intelligence (XAI) for Home Energy Transparency:** Post-hoc feature attribution (TreeSHAP, KernelSHAP, LIME), local waterfall/force explanations, dual-layer explainability (prediction vs rule-based decision), and user trust.
- **Section 2.6 — Embedded Edge Metering, Microcontroller Firmware, & Hardware-in-the-Loop Validation:** Microcontroller smart meters (ESP32/ESP32-S3), current/voltage sensing (CT/ZMPT101B vs ADE7953 vs PZEM-004T), FreeRTOS dual-core task decoupling, relay safety interlocks, and agentic IoT coordination.
- **Section 2.7 — Cross-Cutting Synthesis & Research Gap Formulation:** The Triad Convergence Gap: How existing works isolate forecasting, optimization, or XAI, leaving a critical gap for a unified, risk-aware, explainable, edge-verified residential HEMS.

---

## 2. Revised 6 Publication-Quality Comparison Tables Plan

### Table A — Main HEMS & Literature Landscape Comparison Matrix
- **Purpose:** Provide an overarching taxonomy of residential energy management systems, benchmarking state-of-the-art literature against the core triad dimensions: Solar Forecasting, Load Forecasting, Uncertainty Quantification (UQ), Explainable AI (XAI), and Physical Edge Actuation.
- **Proposed Columns:** `Study & Year`, `Verification Tier`, `Optimization / Decision Method`, `Forecasting Paradigm`, `Uncertainty Handling (UQ)`, `XAI Mechanism`, `Hardware / Testbed Validation`, `Primary Limitations`.
- **Candidate Papers:**
  - `P01` (Nejati Amiri et al., 2026 | Tier 2): State-of-the-art DRL + battery degradation + SHAP benchmark.
  - `P02` (Devanathan et al., 2025 | Core Benchmark): Direct residential solar forecasting + priority scheduling in a sensor-free web platform.
  - `P03` (Yuan et al., 2025 | Tier 2): Closed-loop MPC/MILP smart meter benchmark with Typhoon HIL validation.
  - `P08` (Huy et al., 2023 | Tier 2): Embedded Raspberry Pi 4 edge decision node running offline MILP surrogate neural network.
  - `P26` (Sesay et al., 2026 | Tier 2): Quantile CNN-LSTM probabilistic load forecasting coupled with battery scheduling.
  - `P31` (Javadi et al., 2021 | Tier 2): Mathematical Conditional Value-at-Risk (CVaR) smart home energy dispatch.
  - `P36` (Devanathan et al., 2025 | Tier 2): XGBoost load forecasting with dual SHAP and LIME explainability on UCI benchmark data.
  - `P39` (Teixeira et al., 2025 | Tier 2): LightGBM energy forecaster with SHAP rule translation for building automation.
  - `P42` (de Sousa et al., 2026 | Core Benchmark): ESP32-S3 physical smart meter with ADE7953 metrology IC and edge telemetry.
  - `P51` (Rivkin et al., 2025 | Core Benchmark): Multi-agent AIoT smart home system with Home Assistant physical actuation.
  - **Proposed System (Solar-Aware HEMS):** Rule-based risk decision engine ($k 	imes \sigma$), XGBoost/RF non-circular forecasting, TreeSHAP + natural language dual XAI, ESP32 dual-core FreeRTOS + HTTP REST.
- **Evidence Source:** Author abstracts, methodology sections, and verified extraction entries in `Structured_Literature_Extraction_Table.xlsx`.
- **Why Needed:** Visually and indisputably proves that no prior work integrates UQ, XAI, and Physical Edge Actuation simultaneously.

---

### Table B — Residential Solar & Load Forecasting Frameworks Comparison
- **Purpose:** Contrast predictive architectures, input feature representations, weather API ingestion, temporal horizons, and target leakage prevention across solar and household load domains.
- **Proposed Columns:** `Study & Year`, `Verification Tier`, `Target Domain`, `Model Architecture`, `Input Features & Data Feeds`, `Dataset & Horizon`, `Evaluated Metrics`, `Target Leakage & Circularity Status`.
- **Candidate Papers:**
  - `P18` (Brester et al., 2023 | Tier 2): Solar PV regression using NWP weather feeds (temperature, solar radiation, humidity).
  - `P19` (Hossain et al., 2020 | Tier 2): LSTM solar forecasting using synthetic weather features.
  - `P20` (G R et al., 2025 | Tier 2): Residential short-term load forecasting using XGBoost-ANN on UCI benchmark data.
  - `P22` (Irankhah et al., 2024 | Tier 2): Multi-horizon deep neural network load forecasting in residential buildings.
  - `P25` (Forootani et al., 2022 | Tier 2): Feature engineering framework proving gradient boosted trees outperform deep networks for individual residential load.
  - `P36` (Devanathan et al., 2025 | Tier 2): Multi-scale XGBoost load model evaluated on UCI dataset.
  - **Proposed System (Solar-Aware HEMS):** Solar: Non-circular Open-Meteo features (cloud cover, temp, humidity, wind); Load: Historical lag features ($P_{t-1}, P_{t-24}$) + calendar variables; Chronological splitting.
- **Evidence Source:** Published feature lists, model specifications, and dataset descriptions.
- **Why Needed:** Justifies our non-circular feature engineering and chronological train/test split methodology against literature baselines.

---

### Table C — Uncertainty Quantification & Risk Methods Comparison
- **Purpose:** Compare mathematical formulations for handling forecast stochasticity, distinguishing between point forecasts, prediction intervals, distribution-free guarantees, and tail financial risk bounds.
- **Proposed Columns:** `Study & Year`, `Verification Tier`, `UQ Mathematical Formulation`, `Target Risk Metric`, `Error Distribution Assumption`, `Downstream HEMS Integration`, `Computational Overhead`.
- **Candidate Papers:**
  - `P26` (Sesay et al., 2026 | Tier 2): Quantile regression with Pinball Loss for multi-interval load forecasting.
  - `P27` (Suresh et al., 2026 | Tier 2): Non-parametric Adaptive Conformal Inference providing finite-sample coverage guarantees.
  - `P29` (Yang et al., 2024 | Tier 2): Hybrid quantile regression with multi-objective knee point optimization.
  - `P31` (Javadi et al., 2021 | Tier 2): Conditional Value-at-Risk (CVaR) mathematical formulation bounding tail distribution losses.
  - `P32` (van der Meer et al., 2021 | Tier 2): Stochastic Model Predictive Control (SMPC) with scenario tree generation for battery buffer sizing.
  - **Proposed System (Solar-Aware HEMS):** Empirical safety margin ($k 	imes \sigma$), heteroskedastic conditional error bucketing (cloud cover / hour-of-day), and empirical test-set coverage curve calibration.
- **Evidence Source:** Mathematical formulations, loss functions, and optimization constraints in source papers.
- **Why Needed:** Demonstrates why our $k 	imes \sigma$ empirical coverage formulation provides an optimal trade-off between statistical validity, mathematical transparency, and edge computational simplicity.

---

### Table D — Explainable AI (XAI) Methodological Comparison
- **Purpose:** Analyze feature attribution techniques, explainability scopes, interpretability formats, and execution latencies in energy systems.
- **Proposed Columns:** `Study & Year`, `Verification Tier`, `XAI Method`, `Attribution Level (Global / Local)`, `Target Model Explained`, `Visual Representation Formats`, `Natural Language Rule Translation`, `Edge Execution Feasibility`.
- **Candidate Papers:**
  - `P01` (Nejati Amiri et al., 2026 | Tier 2): SHAP value attribution on deep Q-networks for microgrid action transparency.
  - `P35` (Aduama et al., 2026 | Tier 2): TreeSHAP summary, waterfall, and interaction values on voting ensemble solar models.
  - `P36` (Devanathan et al., 2025 | Tier 2): Dual SHAP and LIME local feature ranking on XGBoost load models.
  - `P39` (Teixeira et al., 2025 | Tier 2): TreeSHAP attribution automated translation into natural language decision rules for building gateways.
  - `P41` (Bhandary et al., 2024 | Tier 2): SHAP beeswarm and local force plots for residential consumer load interpretation.
  - **Proposed System (Solar-Aware HEMS):** Dual-layer decoupled XAI: (1) Model-level TreeSHAP feature attribution (summary, force, waterfall) + (2) System-level rule-based natural language explanation of safety margins, surplus deficits, and deferral recommendations.
- **Evidence Source:** Published XAI pipeline architectures and visualization implementations.
- **Why Needed:** Validates our dual-layer XAI framework that strictly separates model-level prediction explanations from system-level decision causality.

---

### Table E — Hardware / IoT Benchmark Comparison
- **Purpose:** Compare physical testbeds, microcontroller platforms, electrical metrology interfaces, telemetry protocols, safety interlocks, and local decision latencies.
- **Proposed Columns:** `Study & Year`, `Verification Tier`, `Edge Microcontroller / SBC`, `AC Metrology / Sensor Interface`, `Telemetry Protocol & Infrastructure`, `Relay / Switching Hardware`, `Safety Interlock / Dead-Time`, `Decision Latency`, `Firmware Architecture`.
- **Candidate Papers:**
  - `P03` (Yuan et al., 2025 | Tier 2): Typhoon HIL 402 power emulator connected to DSP controller via proprietary bus.
  - `P08` (Huy et al., 2023 | Tier 2): Raspberry Pi 4 SBC acting as local HEMS edge decision node.
  - `P42` (de Sousa et al., 2026 | Core Benchmark): Custom ESP32-S3 PCB + ADE7953 metrology IC + MQTT/HTTP telemetry to Dockerized backend.
  - `P43` (Pradhan et al., 2025 | Core Benchmark): ESP32 NodeMCU + PZEM-004T v3.0 TTL UART AC power sensor + Firebase cloud.
  - `P44` (Singh et al., 2025 | Core Benchmark): ESP32 MCU + Dual SCT-013 current transformers + 30A electromagnetic safety disconnect relay + SMS/MQTT alerts.
  - `P45` (Siregar et al., 2023 | Core Benchmark): ESP32 DevKit + PZEM-004T power sensor + 10A relay + Blynk IoT cloud platform.
  - `P47` (Franco et al., 2021 | Core Benchmark): Commercial smart plugs with ZigBee/WiFi coordinator gateway for individual appliance monitoring.
  - `P51` (Rivkin et al., 2025 | Core Benchmark): Raspberry Pi Home Assistant gateway interfacing with commercial ZigBee/Matter smart plugs and switches.
  - **Proposed System (Solar-Aware HEMS):** ESP32 30-Pin DevKit + ACS712 current (ADC1_CH6) + ZMPT101B voltage (ADC1_CH7) + DHT22 + 2x 4-Channel Songle Relay Banks (Grid/Solar) with 300 ms software break-before-make interlock + Dual-Core FreeRTOS + HTTP REST (`/ingest`, `/api/device/status`).
- **Evidence Source:** Core Benchmark DOI/metadata-verified publications and active firmware source code (`firmware.ino`, `config.h`).
- **Why Needed:** Demonstrates physical feasibility, metrology accuracy, break-before-make transfer safety, and real-time edge execution against published academic hardware.

---

### Table F — Cross-Cutting Synthesis & Research Gap Novelty Mapping
- **Purpose:** Explicitly map identified gaps across the six thematic literature domains to our specific implemented architectural solutions, establishing the definitive bridge between Chapter 2 (Literature Review) and Chapter 3 (Methodology).
- **Proposed Columns:** `Thematic Pillar`, `Prevailing Literature Limitation`, `Representative Citations`, `Our Architectural Solution`, `Core Academic Contribution`.
- **Candidate Content Areas:**
  1. *HEMS Scheduling:* Heavy optimization / opaque DRL $
ightarrow$ Lightweight rule engine with safe surplus and optimal deferral window ($t^*$).
  2. *Solar Forecasting:* Circular GTI leakage $
ightarrow$ Non-circular meteorological forecast features with chronological splits.
  3. *Load Forecasting:* Static contemporaneous inputs $
ightarrow$ Historical lag-feature engineering ($P_{t-1}, P_{t-24}$) with recursive multi-step forecasting disclosure.
  4. *Uncertainty Modeling:* Point forecasting / opaque black-box UQ $
ightarrow$ Empirical $k 	imes \sigma$ safety margin with heteroskedastic conditional error bucketing and coverage validation.
  5. *Explainability:* Isolated single-layer or merged explanations $
ightarrow$ Dual-layer decoupled XAI (TreeSHAP for model attribution + Rule engine for system decisions).
  6. *Hardware Realization:* Simulation-only / ungrounded telemetry $
ightarrow$ Dual-core FreeRTOS ESP32 controller with 300 ms break-before-make interlock and HTTP REST telemetry.
- **Evidence Source:** Synthesis across the reviewed 58-paper corpus (58 DOI/Metadata Verified and Extraction Audited studies) and Project Experiment Results (Repository Artifacts Inspected).
- **Why Needed:** Summarizes the novel contributions of the research in a clear, reviewer-ready format.
