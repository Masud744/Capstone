# Master System Architecture & End-to-End Dataflow Specification

> **Project Title:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework  
> **System Identity:** Solar-Aware HEMS  
> **Audit Status:** `[VERIFIED]` (Authoritative blueprint integrating all software, ML, database, frontend, and embedded hardware subsystems)  
> **Audit Date:** August 2026  
> **Document Role:** Master architectural blueprint and complete dataflow specification for capstone thesis system-architecture chapter and journal paper systems modeling.

---

## 1. Multi-Tier End-to-End System Topology

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                 END-TO-END HEMS SYSTEM ARCHITECTURE                                   │
└────────────────────────────────────────────────────────────────────────────────────────────────────────┘

 [1. DATA PROVENANCE & FORECASTING TIER]
  ├── Open-Meteo NWP Forecast (Kaliakair, BD) ──> Solar Random Forest (R² = 0.9547) ──> ŷ_solar(t)
  └── Household Historical Telemetry/Benchmark ───> Load Random Forest (R² = 0.5929)  ──> ŷ_load(t)
                                                          │
                                                          ▼
 [2. STATISTICAL RISK & UNCERTAINTY TIER]
  ├── Solar Heteroskedastic Cloud Buckets (σ_solar) ──> Safe Solar = max(0, ŷ_solar - k·σ_solar)
  ├── Load Heteroskedastic Diurnal Blocks (σ_load)  ──> Cons Load  = ŷ_load + k·σ_load
  └── Risk Multiplier (k = 1.0) ──────────────────────> Safe Surplus = Safe Solar - Cons Load
                                                          │
                                                          ▼
 [3. TWO-LAYER EXPLAINABLE AI (XAI) TIER]
  ├── Layer 1: TreeSHAP Feature Attributions (φ_i) ────> "Why did ML predict this value?"
  └── Layer 2: Deterministic Rule-Based Reasoning ────> "Why was the appliance ALLOWED/DENIED?"
                                                          │
                                                          ▼
 [4. CLOUD BACKEND & DATABASE TIER (FastAPI + Supabase)]
  ├── FastAPI Asynchronous Service Layer (10 Routers, Pydantic Type-Safety)
  ├── Supabase Managed PostgreSQL (10 Relational Tables, RLS, Zero-Trust RBAC)
  └── Energy Accounting Engine (Asia/Dhaka Day Bounds, Trapezoidal Integration with 300s Gap Cap)
                                                          │
                                ┌─────────────────────────┴─────────────────────────┐
                                ▼                                                   ▼
 [5. USER PRESENTATION TIER]                                         [6. EMBEDDED IoT HARDWARE TIER]
  ├── React 18 + TypeScript Glassmorphic UI                           ├── ESP32 Dual-Core (240 MHz, FreeRTOS)
  │   ├── 8 Core Operational Views                                   │   ├── Core 1: 1.5–2 kHz AC Sampling
  │   ├── Data Honesty Badge System                                  │   │   ├── ZMPT101B Voltage (GPIO 35)
  │   └── Interactive SHAP Visualizations                            │   │   ├── ACS712 Current (GPIO 34)
  └── SolarMate AI Conversational Assistant                          │   │   └── SOLE WRITER: 8 Relay Coils
      ├── Groq LLaMA-3.3-70B API Client                              │   │       ├── Grid Bank (16/17/18/19)
      ├── 10 Deterministic Read Tools                                │   │       └── Solar Bank (21/22/23/13)
      ├── ZERO Relay Actuation Safety Guard                          │   │   ├── 300ms Dead-Time Interlock
      └── 2-Step Solar Confirmation Flow                             │   │   └── 4x Selectors (26/27/32/33)
                                                                     │   └── Core 0: HTTPS Telemetry & Poll
                                                                     └── SmartProv v2.1.3 Captive Portal (NVS)
```

---

## 2. Comprehensive Subsystem Interaction Dataflow

```mermaid
sequenceDiagram
    autonumber
    participant UI as React Dashboard / SolarMate AI
    participant API as FastAPI Backend Engine
    participant DB as Supabase PostgreSQL
    participant ML as ML & Risk Pipeline (RF + σ)
    participant HW0 as ESP32 Core 0 (Network)
    participant HW1 as ESP32 Core 1 (Local Control)
    participant RLY as 8-Relay Matrix & AC Loads

    Note over HW1,RLY: Continuous 1.5-2.0 kHz Synchronous AC Sampling & Selector Polling
    HW1->>HW1: sampleCycle() -> V_RMS, I_RMS, P_real, PF, Energy
    HW1->>HW0: Push snapshot via Thread-Safe Mutex

    HW0->>API: HTTPS POST /ingest (Telemetry Packet)
    API->>DB: Insert into `sensor_readings` (Immutable Time-Series)
    API-->>HW0: HTTP 200 OK + Pending Command Queue

    Note over UI,ML: User Requests Appliance Schedule Check
    UI->>API: POST /device/check (Device: 1.2 kW, Duration: 2h)
    API->>ML: Query ŷ_solar(t), ŷ_load(t), σ_solar, σ_load
    ML-->>API: Return Safe Surplus Horizon across [t, t+2h)
    API->>API: Evaluate min(Safe Surplus) >= 1.2 kW
    API-->>UI: Return Decision Verdict (ALLOW/DENY) + SHAP Attribution

    Note over UI,HW1: User Actuates Relay via Dashboard or Physical Selector
    UI->>API: POST /device/control (Load 1 -> SOLAR)
    API->>DB: Update `device_status` (desired_source='solar', cmd_time=now())
    HW0->>API: GET /device/status (Poll every 1500ms)
    API-->>HW0: Return desired_source='solar'
    HW0->>HW1: Post Command to FreeRTOS Queue

    HW1->>RLY: 1. De-energize Grid Relay L1 (GPIO 16 HIGH)
    HW1->>HW1: 2. Hold 300 ms Break-Before-Make Safety Dead-Time
    HW1->>RLY: 3. Energize Solar Relay L1 (GPIO 21 LOW)
    HW1->>HW1: 4. applied_source updated to 'solar'
    HW1->>HW0: Push updated state to Telemetry Mutex
    HW0->>API: POST /ingest (applied_source='solar' confirmed)
    API->>DB: Reconcile state & clear in-flight command window
```

---

## 3. Subsystem Architectural Summaries

### 3.1 Tier 1: Machine Learning & Forecasting
- **Solar Forecasting:** Corrected Random Forest model ($R^2 = 0.9547$, $\text{MAE} = 0.0641\text{ kW}$) predicting from 7 non-circular forecast features.
- **Load Forecasting:** Corrected Random Forest model ($R^2 = 0.5929$, $\text{MAE} = 0.3321\text{ kW}$) predicting from 16 non-leaky autoregressive/rolling/calendar features, outperforming the naive persistence baseline by $+69.39\%$.
- **Cold-Start Fallback:** 2,016-bin empirical conditional expectation matrix $\mathbb{E}[\text{Feature} \mid \text{month}, \text{day}, \text{hour}]$ guaranteeing seamless initialization without synthetic database insertions.

### 3.2 Tier 2: Statistical Risk & Explainable AI
- **Heteroskedastic Uncertainty:** Bucketed $\sigma_{\text{solar}}$ (Clear: $0.0851\text{ kW}$, Overcast: $0.1386\text{ kW}$) and bucketed $\sigma_{\text{load}}$ (Night: $0.2662\text{ kW}$, Evening: $0.6075\text{ kW}$).
- **Conservative Multiplier ($k = 1.0$):** Selected at the marginal coverage inflection point, providing $93.92\%$ solar coverage and $88.36\%$ load coverage while preserving $81.50\%$ solar energy availability.
- **Two-Layer Explainability:** Exact SHAP additive consistency ($\max |e| < 10^{-13}\text{ kW}$) decomposing model predictions, coupled with plain-language deterministic scheduling rules.

### 3.3 Tier 3: Cloud Backend & Relational Database
- **FastAPI Core:** 10 asynchronous routers preloading models on startup, managing 15-second command anti-overwrite windows, and serving REST endpoints with all 42 unit/integration test cases passing.
- **Supabase PostgreSQL:** 10 relational tables enforcing Row Level Security (RLS), first-user admin bootstrapping, and pending-user access blocking (HTTP 403).
- **Energy Accounting:** Continuous trapezoidal Riemann integration aligned with Asia/Dhaka day boundaries (18:00 UTC previous day) and 300s blackout gap protection.

### 3.4 Tier 4: Frontend UI & SolarMate AI
- **React Dashboard:** Fluid glassmorphic dark interface across 8 operational views, backed by strict Data Honesty provenance tags (`[MEASURED]`, `[FORECAST]`, `[CALCULATED]`, `[USER ESTIMATED]`, `[ESTIMATED]`).
- **SolarMate AI:** Groq LLaMA-3.3-70B conversational agent with 10 deterministic tools, zero relay actuation capabilities, and a 2-step confirmation state machine for financial accounting updates.

### 3.5 Tier 5: Embedded IoT Hardware & Dual-Core Firmware
- **ESP32 FreeRTOS:** Core 1 high-priority local loop (sole relay GPIO writer) decoupled from Core 0 network tasks.
- **Dual-Bank Relay Matrix:** 8 active-LOW relays controlling 4 load channels with a mandatory 300 ms software break-before-make dead-time interlock.
- **Local Control:** 4 low-voltage toggle switches with 40 ms software debouncing and immediate physical edge override.
- **SmartProv v2.1.3:** Complete elimination of hardcoded credentials via dynamic captive-portal provisioning with transient heap recovery ($>184\text{ KB}$ free heap).
- **Bench Calibration:** Multi-stage NVS flash persistence (`"hems_cal"`) with verified zero-offsets and voltage scaling ($1.40\%$ error).
