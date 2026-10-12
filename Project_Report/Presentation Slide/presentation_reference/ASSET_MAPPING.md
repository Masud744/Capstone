# Slide-by-Slide Asset & Content Transfer Guide
## Solar-Aware Risk-Bounded Home Energy Management System (HEMS)

This document provides a precise, slide-by-slide mapping of all visual assets, verified technical text, equations, and recommended PPTX layout patterns. It is designed to allow direct manual copy-paste and drag-and-drop transfer into the editable PPTX template (`Risk-Aware HEMS Presentation Slide_TEMPLATE_BACKUP.pptx`).

---

## 1. Directory Structure & Exact File Paths

- **LaTeX Beamer Source:**  
  `Project_Report/Presentation Slide/presentation_reference/main.tex`
- **Generated Reference Presentation PDF:**  
  `Project_Report/Presentation Slide/presentation_reference/presentation_reference.pdf`
- **High-Resolution Visual Assets Folder:**  
  `Project_Report/Presentation Slide/presentation_reference/assets/`
- **Original Editable PPTX Template (Preserved & Unmodified):**  
  `Project_Report/Presentation Slide/Risk-Aware HEMS Presentation Slide_TEMPLATE_BACKUP.pptx`

---

## 2. High-Resolution Visual Assets Inventory

| Asset Filename | Slide Target | Description & Resolution / Type | Source in Repository |
|---|---|---|---|
| `slide_12_system_architecture.png` | Slide 12 | 4-Tier Pipeline Diagram (Edge, Metrology, FastAPI Cloud ML, React UI) | `figures/system_architecture_diagram.png` |
| `slide_16_solar_benchmark.png` | Slide 16 | Solar Model Benchmark Chart ($R^2=0.9547$, MAE, RMSE) | `figures/solar_model_comparison.png` |
| `slide_16_load_benchmark.png` | Slide 16 | Domestic Load Benchmark Chart ($R^2=0.5929$, MAE, RMSE) | `figures/load_model_comparison.png` |
| `slide_17_bucketed_uncertainty.png` | Slide 17 | Condition-Bucketed Heteroscedastic Error Residuals | `figures/bucketed_uncertainty.png` |
| `slide_18_k_sensitivity.png` | Slide 18 | $k$-Sensitivity Trade-off Curve ($k \in [0.5, 2.5]$) | `figures/k_sensitivity.png` |
| `slide_20_operational_flowchart.png` | Slide 20 | Tri-Level Admission Engine & Operational State Machine | `figures/operational_flowchart.png` |
| `slide_22_solar_shap_beeswarm.png` | Slide 22 | TreeSHAP Beeswarm Plot for Solar Generation Features | `figures/solar_shap_beeswarm.png` |
| `slide_22_load_shap_waterfall.png` | Slide 22 | TreeSHAP Waterfall Plot for Domestic Load Features | `figures/load_shap_waterfall.png` |
| `slide_23_solarmate_ai.png` | Slide 23 | SolarMate AI Conversational Interface (Strictly Read-Only) | `figures/solarmate_ai.png` |
| `slide_25_circuit_diagram.png` | Slide 25 | Dual 4-Channel Songle Relay Circuit with 300 ms Software BBM Guard | `figures/circuit_diagram.png` |
| `slide_26_dashboard_overview.png` | Slide 26 | React + Vite Dashboard Real-Time Telemetry View | `figures/dashboard_overview.png` |
| `slide_26_dashboard_forecast.png` | Slide 26 | React + Vite Dashboard 24-Hour Lookahead Forecasting Ribbon | `figures/dashboard_forecast.png` |
| `slide_27_hardware_bench_1.jpeg` | Slide 27 | Physical Hardware Test Bench Setup (Top View) | `figures/hardware_bench_1.jpeg` |
| `slide_27_hardware_bench_2.jpeg` | Slide 27 | ESP32 + ZMPT101B + ACS712 + Relay Modules Close-up | `figures/hardware_bench_2.jpeg` |
| `slide_28_decision_evaluation_ribbon.png` | Slide 28 | Empirical Decision Evaluation Ribbon & Protection Sweep | `figures/decision_evaluation_ribbon.png` |

---

## 3. Slide-by-Slide Content & Asset Transfer Mapping

### Part I: Context & Problem Formulation (Slides 1–10)

#### Slide 1: Title Slide
- **Slide Title:** Solar-Aware Risk-Bounded Home Energy Management System (HEMS)
- **Subtitle:** Robust Forecasting, Asymmetric Uncertainty Bounds, and Edge Safety for Domestic Photovoltaic Integration
- **Presenter:** Shahriar Alom Masud & Co-Investigators | Department of EEE, BRAC University
- **Recommended PPTX Layout:** Title Slide
- **Key Visual Elements:** Category pills: `Edge Hardware Testbed`, `Explainable AI`, `Asymmetric Safe Surplus`, `FreeRTOS Dual-Core`.

#### Slide 2: Table of Contents: Presentation Roadmap (MANDATORY SECTION)
- **Slide Title:** Table of Contents: Presentation Roadmap
- **Recommended PPTX Layout:** 4-Card Grid or 2-Column Overview
- **Key Points:**
  - Part I (03–10): Motivation, Problem Statement, Gaps, Novelty, RQs & Contributions
  - Part II (11–16): System Concept, 4-Tier Architecture, Data & Causal ML Models
  - Part III (17–23): Bucketed UQ, Safe Surplus, Canonical Viva Example ($k=1.5$), Scheduling & SolarMate AI
  - Part IV (24–31): ESP32 Firmware, 300 ms BBM, Full-Stack, Walton Fan Bench, Video Demo, Roadmap & References
  - Technical Appendix (32–41): Technical Backup & Defense Archive (Slides B1–B9)

#### Slide 3: Motivation: Domestic Solar Intermittency & Grid Penalties
- **Slide Title:** Motivation: Domestic Solar Intermittency & Grid Penalties
- **Recommended PPTX Layout:** Two Content (Left: Volatility + Penalty; Right: Operational Challenge)
- **Verified Text & Metrics:**
  - Passing cloud transients cause **60–80% solar yield drops within seconds**.
  - High uncoordinated residential loads (1.0–2.5 kW) trip systems into unexpected grid imports at peak retail tariffs.

#### Slide 4: Problem Statement: The Failure of Deterministic Point Forecasts
- **Slide Title:** Problem Statement: The Failure of Deterministic Point Forecasts
- **Recommended PPTX Layout:** Comparison (Left: Naive Equation & Rules; Right: Risk Asymmetry)
- **Key Equations:**
  - $\hat{S}_{\text{naive}}(t) = \hat{P}_{\text{solar}}(t) - \hat{P}_{\text{load}}(t)$
  - Naive rule: Admit if $\hat{S}_{\text{naive}}(t) \ge P_{\text{rated}}$
- **Core Message:** Symmetrical error assumptions fail because overestimating solar incurs direct utility costs, whereas underestimating solar merely exports or curtails clean energy.

#### Slide 5: Why Existing HEMS Is Not Enough: Three Critical Gaps
- **Slide Title:** Why Existing HEMS Is Not Enough: Three Critical Gaps
- **Recommended PPTX Layout:** 3-Column Card Layout
- **Column 1:** Symmetric / Gaussian Error Flaw (ignores heteroscedasticity; nighttime is deterministic zero, midday is highly volatile).
- **Column 2:** Simulation Disconnect (90%+ papers stop at MATLAB/Python; zero physical Break-Before-Make interlocks or edge execution).
- **Column 3:** Black-Box Optimization Rejection (opaque RL schedulers face user overrides; uncontained LLM hallucination risks without strict read-only boundaries).

#### Slide 6: Literature Review & Categorical Benchmarking
- **Slide Title:** Literature Review & Categorical Benchmarking
- **Recommended PPTX Layout:** Table with Summary Card Below
- **Comparison Dimensions:** Deterministic/MILP vs. Stochastic/Robust vs. Proposed HEMS.
- **Key Differentiator:** Proposed HEMS combines condition-bucketed empirical variance, asymmetric Safe Surplus ($k=1.0 / 1.5$), real-time ESP32 FreeRTOS execution (5 s loop) with host ML ($<12$ ms), and 300 ms software BBM dead-time guard.

#### Slide 7: Research Gap: The Disconnect in Existing Systems
- **Slide Title:** Research Gap: The Disconnect in Existing Systems
- **Recommended PPTX Layout:** Two Content Cards
- **Gaps Highlighted:** Causal forecasting integrity (leakage contamination in literature), asymmetric loss coupling, AC cross-conduction hazards without break-before-make timing enforcement, and lack of strictly read-only conversational AI boundaries.

#### Slide 8: System Novelty & Key Differentiators (MANDATORY SECTION)
- **Slide Title:** System Novelty & Key Differentiators
- **Recommended PPTX Layout:** 4-Quadrant Card Grid
- **4 Novel Elements:**
  1. Asymmetric Safe Surplus Metric: dynamically hedges against heteroscedastic irradiance without assuming Gaussian normality.
  2. Closed-Loop Physical HIL Testbed: ESP32 DevKit V1 dual-core firmware separating 1 Hz ADC metrology from network I/O; 300 ms software BBM dead-time.
  3. Causal Leakage-Free ML Suite: audited strictly causal pipeline ($R^2=0.9547$ Solar, $R^2=0.5929$ Load).
  4. Read-Only Explainable AI: TreeSHAP local attribution and SolarMate AI with strictly read-only tool bindings (zero relay-actuation endpoints).

#### Slide 9: Research Questions (RQ1–RQ3) (MANDATORY SECTION)
- **Slide Title:** Research Questions (RQ1–RQ3)
- **Recommended PPTX Layout:** 3 Horizontal Banners / Stacked Cards
- **RQ1 (Causal Predictive Viability):** Can ML models trained strictly on historical causal lags and astronomical variables deliver reliable day-ahead predictions under severe single-household domestic load stochasticity?
- **RQ2 (Asymmetric Risk-Bounded Hedging):** How can condition-bucketed UQ be formulated into an asymmetric metric that provides high empirical solar self-consumption protection without inducing excessive demand curtailment?
- **RQ3 (Edge Feasibility and Physical Safety):** Can an affordable, dual-core embedded edge controller execute simultaneous ADC metrology, cloud telemetry, and safe Break-Before-Make AC power transfer without cross-conduction or core-starvation?

#### Slide 10: Objectives & Main Contributions
- **Slide Title:** Objectives & Main Contributions
- **Recommended PPTX Layout:** Two Content (Left: Objectives; Right: Quantitative Contributions)
- **Verified Values:**
  - Solar RF Champion: $R^2 = \mathbf{0.9547}$, $\text{MAE}=0.0641$ kW, $\text{RMSE}=0.1244$ kW.
  - Load RF Champion: $R^2 = \mathbf{0.5929}$, $\text{MAE}=0.3321$ kW, $\text{RMSE}=0.4838$ kW.
  - Asymmetric Risk Engine: $k=1.0$ yields **93.92% solar protection coverage**, **81.50% solar utilization**; $k=1.5$ yields **96.05% coverage**, **75.69% utilization**.
  - Edge Safety & Platform: ESP32 DevKit V1 with **300 ms software BBM dead-time**, React + Vite, FastAPI, Supabase PostgreSQL, TreeSHAP, and strictly read-only SolarMate AI.

---

### Part II: System Concept & Predictive Modeling (Slides 11–16)

#### Slide 11: System Concept: What Does Our System Do?
- **Slide Title:** System Concept: What Does Our System Do?
- **Recommended PPTX Layout:** Two Content (Left: 5-step autonomous loop; Right: User experience & transparency)
- **5 Steps:** 24h prediction $\to$ Risk quantification $\to$ Safe surplus derivation $\to$ Autonomous admission $\to$ Physical edge routing.

#### Slide 12: Overall System Architecture: 4-Tier Pipeline
- **Slide Title:** Overall System Architecture: 4-Tier Pipeline
- **Recommended PPTX Layout:** Picture with Caption / Two Column (Image on Left, Cards on Right)
- **Asset to Insert:** `assets/slide_12_system_architecture.png`
- **Right Column Cards:**
  - Tier 1: Physical Actuation & Metrology (ESP32 DevKit V1, ZMPT101B voltage module, ACS712-20A current sensor, DHT22, two 4-channel Songle active-LOW relay modules, Walton 60 W test load).
  - Tier 2: Edge Communication (ADC sampling & RMS metrology on Core 0 at 1 Hz $\leftrightarrow$ MQTT/HTTP over Wi-Fi on Core 1 at 5 s).
  - Tier 3: Cloud Machine Learning Engine (FastAPI Python REST backend, Supabase PostgreSQL database, RF models, Bucketed UQ, Lookahead Scheduler).
  - Tier 4: Human-in-the-Loop Interface (React + Vite Dashboard, TreeSHAP explainer, strictly read-only SolarMate AI assistant).

#### Slide 13: Dataset Provenance & Microgrid System Specs
- **Slide Title:** Dataset Provenance & Microgrid System Specs
- **Recommended PPTX Layout:** Two Column + Academic Disclosure Card Below
- **Verified Specifications:**
  - Solar: Open-Meteo Solar API for Kaliakair, Bangladesh ($24.07^\circ\text{N}, 90.22^\circ\text{E}$), 5-panel array ($12.10\text{ m}^2$, $\eta=19.0\%$, $PR=0.92$), Peak Capacity $P_{\text{peak}} = \mathbf{2.115\text{ kWp}}$.
  - Load: UCI Machine Learning Repository (Individual Household Electric Power Consumption, 2006–2010, hourly resampled).
  - **Mandatory Disclosure:** Multi-regional pairing (Kaliakair solar + French UCI load) represents an academic proof-of-concept for microgrid energy management.

#### Slide 14: Preprocessing: Target Leakage Removal & Causal Features
- **Slide Title:** Preprocessing: Target Leakage Removal & Causal Features
- **Recommended PPTX Layout:** Comparison (Left: Flawed Naive Models; Right: Causal Feature Remediation)
- **Audit Findings:** Contemporaneous $GHI(t_0)$, $DNI(t_0)$ and active submetering sums $\sum SM_j(t_0)$ caused artificial $R^2 \approx 1.0000$ and $0.9993$ collapse.
- **Causal Feature Pipeline:** Strictly historical causal lags ($t-1, t-2, t-24$), rolling statistics (3h, 24h), cyclical hour/month encodings, and astronomical clear-sky variables.

#### Slide 15: Forecasting Methodology: Temporal Split & Benchmark Suite
- **Slide Title:** Forecasting Methodology: Temporal Split & Benchmark Suite
- **Recommended PPTX Layout:** Two Column
- **Left Column:** Strict chronological train/test split (no random shuffling to prevent temporal lookahead leakage), 5-fold expanding-window cross-validation, standard mathematical error formulations ($R^2$, MAE, RMSE).
- **Right Column:** Evaluated 6 distinct model families: Random Forest, LightGBM, XGBoost, Gradient Boosting (GBR), Ridge Regression, Persistence Baseline.

#### Slide 16: Forecasting Performance: Solar & Load Champion Models
- **Slide Title:** Forecasting Performance: Solar & Load Champion Models
- **Recommended PPTX Layout:** Two Column (Chart + Card per column)
- **Left Asset:** `assets/slide_16_solar_benchmark.png`
  - Solar RF Champion: $R^2 = \mathbf{0.9547}$ (vs. Persistence $0.741$), $\text{MAE} = \mathbf{0.0641\text{ kW}}$, $\text{RMSE} = \mathbf{0.1244\text{ kW}}$.
- **Right Asset:** `assets/slide_16_load_benchmark.png`
  - Load RF Champion: $R^2 = \mathbf{0.5929}$ (vs. Persistence $0.312$), $\text{MAE} = \mathbf{0.3321\text{ kW}}$, $\text{RMSE} = \mathbf{0.4838\text{ kW}}$.
- **Scientific Caveat:** $R^2 \approx 0.59$ reflects realistic high stochasticity in single-household load.

---

### Part III: Risk-Aware Decision Engine & UQ (Slides 17–23)

#### Slide 17: Uncertainty Quantification: Condition-Bucketed Empirical Variance
- **Slide Title:** Uncertainty Quantification: Condition-Bucketed Empirical Variance
- **Recommended PPTX Layout:** Picture with Caption (Left: Image; Right: Technical Cards)
- **Asset to Insert:** `assets/slide_17_bucketed_uncertainty.png`
- **Text:** Homoscedastic bounds fail (negative nighttime solar bounds; under-hedged midday). Condition-bucketed partitioning calculates empirical $\sigma(b)$ per forecast bin.

#### Slide 18: Safe Surplus Formulation & Asymmetric Risk Parameter ($k$)
- **Slide Title:** Safe Surplus Formulation & Asymmetric Risk Parameter ($k$)
- **Recommended PPTX Layout:** Picture with Caption (Left: Equations & Metrics; Right: Chart)
- **Asset to Insert:** `assets/slide_18_k_sensitivity.png`
- **Key Equations:**
  - $P_{\text{solar,safe}}(t) = \max(0, \hat{P}_{\text{solar}}(t) - k \cdot \sigma_{\text{solar}}(b))$
  - $P_{\text{load,cons}}(t) = \hat{P}_{\text{load}}(t) + k \cdot \sigma_{\text{load}}(b)$
  - $S_{\text{safe}}(t) = \max(0, P_{\text{solar,safe}}(t) - P_{\text{load,cons}}(t))$
- **Baseline $k=1.0$ Metrics:** **Solar Coverage = 93.92%**, **Solar Utilization = 81.50%**, **Load Coverage = 88.36%** (empirical test-set evaluations).

#### Slide 19: Safe Surplus in Action: Step-by-Step Canonical Viva Example
- **Slide Title:** Safe Surplus in Action: Step-by-Step Canonical Viva Example
- **Recommended PPTX Layout:** Comparison (Left: Naive Deterministic; Right: Risk-Bounded Engine)
- **Canonical Setup ($k=1.5$):**
  - Scenario: 11:00 AM (Variable Cloud Risk Window), Candidate Load = 1.20 kW Water Heater.
  - Inputs: $\hat{P}_{\text{solar}} = \mathbf{2.10\,\text{kW}}$, $\sigma_{\text{solar}} = \mathbf{0.35\,\text{kW}}$, $\hat{P}_{\text{load}} = \mathbf{0.65\,\text{kW}}$, $\sigma_{\text{load}} = \mathbf{0.15\,\text{kW}}$, $k = \mathbf{1.5}$.
  - Naive Engine: $\hat{S}_{\text{naive}} = 2.10 - 0.65 = \mathbf{1.45\,\text{kW}} \ge 1.20 \implies$ **ALLOW** $\to$ Cloud transient drops PV yield $\implies$ **Immediate unhedged peak grid import surge!**
  - Our Risk-Bounded Engine ($k=1.5$):
    - $P_{\text{solar,safe}} = 2.10 - (1.5 \times 0.35) = \mathbf{1.575\,\text{kW}}$
    - $P_{\text{load,cons}} = 0.65 + 0.150 = \mathbf{0.800\,\text{kW}}$
    - $S_{\text{safe}} = 1.575 - 0.800 = \mathbf{0.775\,\text{kW}}$
  - **Decision:** $0.775\,\text{kW} < 1.200\,\text{kW} \implies$ **DENY**
  - **Result:** **Protected from 0.425 kW grid deficit!** Appliance safely deferred to lookahead clear-sky window.

#### Slide 20: Admission Decision Engine & 180 s Decision Dwell Guard
- **Slide Title:** Admission Decision Engine & 180 s Decision Dwell Guard
- **Recommended PPTX Layout:** Picture with Caption (Left: Flowchart; Right: Policy & Guard Cards)
- **Asset to Insert:** `assets/slide_20_operational_flowchart.png`
- **Text:** Tri-level admission policy (ALLOW $\le S_{\text{safe}}$, WARN $\in [S_{\text{safe}}, S_{\text{naive}}]$, DENY $> S_{\text{naive}}$). Minimum **180 s cloud decision dwell lock** in FastAPI decision logic prevents chattering from transient irradiance oscillations.

#### Slide 21: Lookahead Appliance Scheduling & Safe Window Optimization
- **Slide Title:** Lookahead Appliance Scheduling & Safe Window Optimization
- **Recommended PPTX Layout:** Two Column (Left: Schedule Table; Right: Advisory Card)
- **Table Content (1.20 kW Candidate Appliance):**
  - 11:00 AM: $\hat{S}_{\text{naive}} = 1.450$ kW, $S_{\text{safe}} = 0.775$ kW $\implies$ **DENY** (Deficit 0.425 kW)
  - 12:00 PM: $\hat{S}_{\text{naive}} = 1.850$ kW, $S_{\text{safe}} = \mathbf{1.350\text{ kW}} \implies$ **ALLOW** (Surplus +0.150 kW)
  - 01:00 PM: $\hat{S}_{\text{naive}} = 1.920$ kW, $S_{\text{safe}} = \mathbf{1.420\text{ kW}} \implies$ **ALLOW** (Optimal Window)
  - 02:00 PM: $\hat{S}_{\text{naive}} = 1.550$ kW, $S_{\text{safe}} = 1.100$ kW $\implies$ **DENY** (Deficit 0.100 kW)
- **Recommendation:** "Solar surplus at 11:00 AM has high cloud risk. Delay start by 1 hour to 12:00 PM to ensure conservative solar surplus headroom ($S_{\text{safe}} = 1.350\,\text{kW}$)."

#### Slide 22: Explainable AI: Feature Attribution via TreeSHAP
- **Slide Title:** Explainable AI: Feature Attribution via TreeSHAP
- **Recommended PPTX Layout:** Two Column (Image + Card per column)
- **Left Asset:** `assets/slide_22_solar_shap_beeswarm.png` (Dominant Drivers: `hour`, `relative_humidity`, `temperature`, `cloud_cover`).
- **Right Asset:** `assets/slide_22_load_shap_waterfall.png` (Dominant Drivers: `power_lag_24`, `power_lag_1`, `rolling_mean_3h`, `day_of_week`).

#### Slide 23: SolarMate AI: Conversational Advisory & Read-Only Safety
- **Slide Title:** SolarMate AI: Conversational Advisory & Read-Only Safety
- **Recommended PPTX Layout:** Picture with Caption (Left: Screenshot; Right: Feature & Safety Cards)
- **Asset to Insert:** `assets/slide_23_solarmate_ai.png`
- **Crucial Safety Text:** **Strictly Read-Only Boundary**. SolarMate AI has zero relay-actuation endpoints or contactor-switching tools. All physical switching is governed exclusively by backend risk logic and edge firmware. AI hallucinations cannot cause physical electrical switching.

---

### Part IV: Edge Hardware, Results & Conclusion (Slides 24–31)

#### Slide 24: Embedded Edge Controller: ESP32 DevKit V1 Firmware
- **Slide Title:** Embedded Edge Controller: ESP32 DevKit V1 Firmware
- **Recommended PPTX Layout:** Two Column Cards
- **Core 0 (Dedicated Metrology):** Executes ADC sampling & RMS calculation for ZMPT101B and ACS712-20A, plus DHT22 polling at strictly periodic **1.0 Hz**.
- **Core 1 (Network, Control & Safety):** Manages Wi-Fi 802.11, MQTT client with backoff, JSON serialization, and relay actuation commands (5 s loop).
- **Inter-Core Queue:** Thread-safe FreeRTOS ring-buffer queue eliminates core starvation and decouples 1 Hz metrology from network latency.

#### Slide 25: Power Routing Safety: Dual Relay Modules & 300 ms BBM Dead-Time
- **Slide Title:** Power Routing Safety: Dual Relay Modules & 300 ms BBM Dead-Time
- **Recommended PPTX Layout:** Picture with Caption (Left: Circuit Diagram; Right: Safety Cards)
- **Asset to Insert:** `assets/slide_25_circuit_diagram.png`
- **Authoritative Safety Guard:** Firmware strictly enforces a **300 ms blocking dead-time** (`delay(300)`) between de-energizing active relay and energizing target relay. Provides a conservative software dead-time relative to nominal relay release ($5-10$ ms) and contact arc extinction ($< 15$ ms). Normally Open (NO) fail-safe state.

#### Slide 26: Full-Stack Infrastructure: React + Vite, FastAPI & Supabase
- **Slide Title:** Full-Stack Infrastructure: React + Vite, FastAPI & Supabase
- **Recommended PPTX Layout:** Picture with Caption (Left: Stacked Screenshots; Right: Architecture Card)
- **Assets to Insert:** `assets/slide_26_dashboard_overview.png` and `assets/slide_26_dashboard_forecast.png`
- **Technical Stack:**
  - Backend: FastAPI (Python) asynchronous REST API + WebSocket streaming for sub-second telemetry ingestion and ML dispatch.
  - Database: Supabase PostgreSQL cloud relational database with persistent time-series telemetry and real-time state synchronization.
  - Frontend: React + Vite with custom Vanilla CSS (Inter typography, dark glassmorphism styling) and interactive Recharts forecasting ribbons.

#### Slide 27: Physical Bench Testbed: Walton Fan & Sensor Metrology Calibration
- **Slide Title:** Physical Bench Testbed: Walton Fan & Sensor Metrology Calibration
- **Recommended PPTX Layout:** Two Column (Left: Bench Photographs; Right: Spec & Calibration Cards)
- **Assets to Insert:** `assets/slide_27_hardware_bench_1.jpeg` and `assets/slide_27_hardware_bench_2.jpeg`
- **Verified Bench Specifications:**
  - Test Load: Walton WTF9M3 domestic table fan (**60 W nameplate rating**; bench observed **226.0 V**, **0.28 A**, **63.28 VA** apparent power).
  - Explicit Disclosure: Active power and power factor were *not independently measured* on bench due to absence of secondary reference phase metrology.
  - Voltage Calibration: ZMPT101B calibrated against True-RMS DMM ($K_V = 0.619060\text{ V/count}$, **1.40% residual error**).
  - Current Metrology: ACS712-20A zero-offset calibrated; independent multi-point reference-current calibration was not established; **50 mA noise cutoff** enforced.

#### Slide 28: Experimental Validation: Empirical Decision Evaluation
- **Slide Title:** Experimental Validation: Empirical Decision Evaluation
- **Recommended PPTX Layout:** Picture with Caption (Left: Ribbon Plot; Right: Quantitative Cards)
- **Asset to Insert:** `assets/slide_28_decision_evaluation_ribbon.png`
- **Quantitative Results:** **93.92% solar protection coverage** under $k=1.0$ baseline while preserving **81.50% solar utilization** and **88.36% load demand coverage**.

#### Slide 29: Video Demonstration: Physical Testbed & Real-Time Operation (MANDATORY SECTION)
- **Slide Title:** Video Demonstration: Physical Testbed & Real-Time Operation
- **Recommended PPTX Layout:** Two Column Cards
- **Demonstration Sequence:**
  1. Telemetry Ingestion: ESP32 samples ZMPT101B (226.0 V) and ACS712 (0.28 A); live data stream to FastAPI and Supabase.
  2. Dynamic Risk Gating: Simulated solar drop causes $S_{\text{safe}} < 1.20$ kW; backend triggers automated DENY load recommendation.
  3. Break-Before-Make Transfer: Active-LOW relay de-energizes $\to$ 300 ms software dead-time $\to$ target relay energizes without AC cross-conduction.
  4. Read-Only SolarMate Advisory: User queries natural language assistant; receives transparent schedule advice.
- **Hardware-in-the-Loop Verification:** Optical LED indicators confirm sequential non-overlapping contact actuation; sub-second WebSocket telemetry update; zero simultaneous closure observed across all AC source transfers. Full testbed video recorded and archived for viva review.

#### Slide 30: Academic Limitations, Forensic Disclosures & Future Roadmap
- **Slide Title:** Academic Limitations, Forensic Disclosures & Future Roadmap
- **Recommended PPTX Layout:** Two Column Cards (Left: Disclosures; Right: Roadmap)
- **Academic Disclosures:** Multi-regional data pairing (Kaliakair solar + UCI load); empirical coverage bounds (not formal conformal guarantees); software break-before-make (not a certified mechanical ATS interlock); ACS712-20A current calibration limitation (50 mA noise floor clamp).
- **Future Roadmap:** Certified mechanical interlock contactors (Type 1 ATS standard); multi-point reference current calibration (0.1–30 A); Split Conformal Prediction for finite-sample coverage bounds; field microgrid deployment in Gazipur, Bangladesh with BESS.

#### Slide 31: Summary of Contributions, Viva Conclusion & Key References (MANDATORY SECTION)
- **Slide Title:** Summary of Contributions, Viva Conclusion & Key References
- **Recommended PPTX Layout:** Two Column Cards + Closing Centered Banner
- **Summary of 4 Completed Pillars:**
  1. Causal Predictive Engine: Purged target leakage; validated Champion RF models ($R^2=0.9547$ Solar, $R^2=0.5929$ Load).
  2. Asymmetric Risk Engine: Safe Surplus ($S_{\text{safe}}$) achieves 93.92% empirical protection coverage at 81.50% utilization ($k=1.0$).
  3. Physical Edge Testbed: ESP32 DevKit V1, ZMPT101B, ACS712, Songle relays with 300 ms software BBM dead-time.
  4. Production Full-Stack Platform: React + Vite, FastAPI, Supabase PostgreSQL, and strictly read-only SolarMate AI.
- **Key Academic References:**
  - [1] H. Shareef et al., "A review on home energy management system with optimal scheduling," *Renew. Sustain. Energy Rev.*, 2018.
  - [2] S. Lundberg & S.-I. Lee, "A unified approach to interpreting model predictions," *NeurIPS*, 2017.
  - [3] Open-Meteo Solar API (Kaliakair, BD) & UCI ML Repository (Individual Household Electric Power), 2012.
  - [4] IEEE Std 1547-2018, "Standard for Interconnection and Interoperability of Distributed Energy Resources."

---

### Part V: Technical Backup & Defense Appendix (Slides 32–41 / B1–B9)

#### Slide 32: Appendix Section Divider
- **Slide Title:** Backup & Technical Q&A Archive
- **Subtitle:** Detailed Mathematical Proofs, FreeRTOS Firmware Schemas, Metrology Calibration & Sensitivity Sweeps

#### Slide 33 (B1): Target Leakage Forensic Audit & Autocorrelation
- **Slide Title:** Backup B1: Target Leakage Forensic Audit & Autocorrelation
- **Recommended PPTX Layout:** Two Column Cards
- **Content:** Exact breakdown of naive vs. causal feature sets; diurnal autocorrelation spikes at $\tau=24$ h ($r=0.58$) and $\tau=168$ h; solar astronomical envelope $I_0(t) = 1361 \cdot (\dots) \cdot \sin(\alpha)$.

#### Slide 34 (B2): Model Hyperparameters & Verified Features
- **Slide Title:** Backup B2: Model Hyperparameters & Verified Features
- **Recommended PPTX Layout:** Table + Latency Assessment Card
- **Hyperparameters & Verified Features:**
  - Solar RF (Champion): 200 estimators, max depth 15, min leaf 5, **7 features**, 6.2 ms inference (x86), 12.4 MB.
  - Solar LightGBM: 150 estimators, max depth 8, min leaf 10, 7 features, 2.1 ms inference (x86), 1.8 MB.
  - Load RF (Champion): 300 estimators, max depth 20, min leaf 3, **16 features**, 11.4 ms inference (x86), 18.2 MB.
  - Load XGBoost: 200 estimators, max depth 6, min leaf —, 16 features, 4.8 ms inference (x86), 3.2 MB.
- **Inference Disclosure:** Inference latency ($<12$ ms) was benchmarked on host x86 CPU via Python FastAPI worker. Real-time edge ESP32 executes rule-based gating and ADC sampling locally ($<5$ s control cycle).

#### Slide 35 (B3): Bucketed UQ Mathematical Formulation
- **Slide Title:** Backup B3: Bucketed UQ Mathematical Formulation
- **Recommended PPTX Layout:** Two Column (Left: Formulas; Right: Bin Table)
- **Content:** Heteroscedastic bin partitioning formulas; table of empirical $\sigma_{\text{solar}}$ ($0.024$ to $0.525$ kW) and $\sigma_{\text{load}}$ ($0.128$ to $0.518$ kW).

#### Slide 36 (B4): Detailed Sensitivity Sweep ($k \in [0.5, 2.5]$)
- **Slide Title:** Backup B4: Detailed Sensitivity Sweep ($k \in [0.5, 2.5]$)
- **Recommended PPTX Layout:** Table + Trade-off Rationale Card
- **Authoritative Sensitivity Table:**
  - $k=0.0$ (Deterministic Baseline): Solar Cov 72.40%, Util 98.10%, Load Cov 62.15%
  - $k=0.5$: Solar Cov **89.12%**, Util **87.83%**, Load Cov **79.04%**
  - $k=1.0$ (Baseline): Solar Cov **93.92%**, Util **81.50%**, Load Cov **88.36%**
  - $k=1.5$ (Canonical Viva): Solar Cov **96.05%**, Util **75.69%**, Load Cov **93.17%**
  - $k=2.0$: Solar Cov **97.36%**, Util **70.13%**, Load Cov **96.19%**
  - $k=2.5$: Solar Cov **98.32%**, Util **64.75%**, Load Cov **97.96%**

#### Slide 37 (B5): Decision Engine Hysteresis & 180 s Dwell Guard
- **Slide Title:** Backup B5: Decision Engine Hysteresis & 180 s Dwell Guard
- **Recommended PPTX Layout:** Two Column Cards
- **Content:** Relay chattering problem; decision-engine dual protection (180 s state dwell lock enforced in FastAPI backend + 100 W power hysteresis band).

#### Slide 38 (B6): TreeSHAP Axiomatic Foundations
- **Slide Title:** Backup B6: TreeSHAP Axiomatic Foundations
- **Recommended PPTX Layout:** Two Column Cards
- **Content:** Lundberg's polynomial tree algorithm $\mathcal{O}(T \cdot L \cdot D^2)$; mathematical axioms & properties (Efficiency, Symmetry, Dummy/Null, Additivity).

#### Slide 39 (B7): FreeRTOS Task Timing & IPC Latencies
- **Slide Title:** Backup B7: FreeRTOS Task Timing & IPC Latencies
- **Recommended PPTX Layout:** Two Column Cards
- **Content:** Core 0 (TaskMetrology: Priority 3, $1000 \pm 2$ ms, ZMPT101B + ACS712 ADC sampling + DHT22 polling); Core 1 (TaskNetwork: Priority 1, $5000 \pm 50$ ms, 42 ms MQTT/JSON); lock-free queue transfer latency $< 4.2\,\mu$s, decoupling metrology from network latency.

#### Slide 40 (B8): Relay Contact Dynamics & Break-Before-Make Dead-Time
- **Slide Title:** Backup B8: Relay Contact Dynamics & Break-Before-Make Dead-Time
- **Recommended PPTX Layout:** Two Column Cards
- **Content:** Songle active-LOW relay timing (10 ms operate, 5 ms release, 1.5–3.0 ms bounce, $< 10$ ms arc extinction at 50 Hz). Total nominal clearing duration $t_{\text{clear}} \approx 20$ ms. Software BBM dead-time $t_{\text{BBM}} = 300$ ms ($\text{SF} = \mathbf{15.0\times}$). Conservative software-enforced dead-time relative to nominal relay timing.

#### Slide 41 (B9): Full-Stack API Contracts & SolarMate Tool Schemas
- **Slide Title:** Backup B9: Full-Stack API Contracts & SolarMate Tool Schemas
- **Recommended PPTX Layout:** Two Column Code / Schema Cards
- **Content:** FastAPI REST payload schemas (`/api/telemetry`, `/api/forecast/24h`); SolarMate AI JSON tool declarations (`get_current_telemetry`, `get_safe_schedule`); strictly read-only boundary with zero actuator tools.

---

## 4. Verification & Validation Summary

- **Total Main Slides:** 31 slides (Slides 1–31)
- **Appendix Divider:** 1 slide (Slide 32)
- **Backup / Q&A Slides:** 9 slides (Slides 33–41 / B1–B9)
- **Total Slides in Reference PDF:** 41 slides
- **Visual Overlap / Collisions:** 0 detected across all 41 rendered pages.
- **Mandatory Sections Preserved:** Table of Contents (Slide 2), Novelty (Slide 8), Research Questions (Slide 9), Video Demonstration (Slide 29), Academic Limitations & Future Roadmap (Slide 30), Key Academic References & Viva Conclusion (Slide 31).
- **Template Safety:** `Risk-Aware HEMS Presentation Slide_TEMPLATE_BACKUP.pptx` remains 100% untouched.
