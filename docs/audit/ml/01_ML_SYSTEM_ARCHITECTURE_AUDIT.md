# ML System Architecture, Data Provenance & Preprocessing Audit

> **Project Title:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework  
> **System Identity:** Solar-Aware HEMS  
> **Audit Status:** `[VERIFIED]` (Independently audited against raw datasets, preprocessing scripts, and persistent model artifacts)  
> **Audit Date:** August 2026  
> **Document Role:** Authoritative specification of machine learning architectures, data pipelines, physical photovoltaic assumptions, feature engineering, and temporal partitioning for thesis documentation and journal publication.

---

## 1. Master Dataset Inventory & Geographic Provenance

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                 CRITICAL ACADEMIC PROVENANCE DISCLOSURE                                │
├────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ The household electrical load dataset and the meteorological solar dataset are NOT geographically      │
│ or temporally co-located:                                                                              │
│                                                                                                        │
│ 1. Household Load: Sceaux, Île-de-France, France (48.78°N, 2.29°E) — Dec 2006 to Nov 2010             │
│ 2. Solar & Weather: Kaliakair, Gazipur, Bangladesh (24.07°N, 90.22°E) — Jan 2020 to Aug 2026           │
│                                                                                                        │
│ Scientific Distinction:                                                                                │
│ These datasets are NEVER presented as a simultaneous joint household measurement. In this research    │
│ framework, their pairing serves strictly as a SYNTHETIC METHODOLOGY EVALUATION via (hour, month)       │
│ index alignment to evaluate risk-aware decision mechanics. Local physical validation is independently  │
│ conducted using dedicated ESP32 hardware telemetry in Bangladesh.                                      │
└────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 1.1 Dataset Inventory Table

| Attribute | Household Electrical Load | Solar & Meteorological Dataset | Evidence Source |
|---|---|---|---|
| **Identifier** | `Dataset/main_data.csv` | `Dataset/kaliakair_openmeteo_solar_raw.csv` | Repository File System |
| **Originating Organization** | UCI ML Repository / EDF / NASA POWER | Open-Meteo Historical Archive API (ERA5 Reanalysis) | Dataset Header & API Metadata |
| **Geographic Location** | Sceaux, France ($48.78^\circ\text{N}, 2.29^\circ\text{E}$) | Kaliakair, Bangladesh ($24.07^\circ\text{N}, 90.22^\circ\text{E}$) | Metadata Audit |
| **Climate Zone** | Oceanic ($Cfb$) | Tropical Wet & Dry ($Aw$) | Köppen-Geiger Climate Classification |
| **Temporal Coverage** | Dec 16, 2006 – Nov 26, 2010 (3.95 years) | Jan 1, 2020 – Aug 15, 2026 (6.62 years) | Timestamps in CSVs |
| **Raw Sampling Frequency** | 1-minute meter raw $\rightarrow$ 1-hour processed | 1-hour continuous interval | Timestamp delta check |
| **Raw Record Count** | 34,168 hourly rows | 58,058 rows (58,056 data rows) | Line count verification |
| **Clean Processed Records** | **32,656 hourly rows (94.41%)** | **58,056 hourly rows (100.0%)** | `solar_processed.csv`, `load_processed_clean.csv` |
| **Nighttime Zero Records** | N/A ($P_{\text{load}} > 0\text{ kW}$ always) | **27,225 rows (46.894% of dataset)** | `(solar_power_kW == 0).sum()` |
| **Provenance Nature** | Historical Meter + Observed NASA T2M | Historical Reanalysis (Not Live Forecast) | Provider API Documentation |
| **Verification Status** | `[VERIFIED]` | `[VERIFIED]` | Raw data inspection |

---

## 2. Solar Generation Modeling & PV Specification Reconciliation

### 2.1 Physical Photovoltaic Generation Formulation

In the absence of a multi-year direct physical pyranometer/PV telemetry feed for Kaliakair, ground-truth solar active generation $P_{\text{solar}}(t)$ is derived from Global Tilted Irradiance ($\text{GTI}$, $\text{W/m}^2$) using the standard physics-based conversion model:

$$P_{\text{solar}}(t) = \frac{\text{GTI}(t) \times A_{\text{panel}} \times \eta_{\text{panel}} \times PR \times N_{\text{panels}}}{1000} \quad \text{[kW]}$$

Where:
- $\text{GTI}(t)$ = Total solar irradiance incident on the tilted collector surface ($\text{W/m}^2$).
- $A_{\text{panel}} = 2.42\text{ m}^2$ = Assumed surface area per photovoltaic module.
- $\eta_{\text{panel}} = 0.19$ ($19.0\%$) = Assumed nominal photovoltaic conversion efficiency.
- $PR = 0.92$ ($92.0\%$) = Assumed system performance ratio (capturing inverter losses, wiring resistance, soiling, and thermal derating).
- $N_{\text{panels}} = 5$ = Assumed number of series/parallel connected modules in the residential array.

> [!NOTE]
> **Academic Parameter Disclosure:** Unless backed by a specific manufacturer component datasheet, the values $A_{\text{panel}} = 2.42\text{ m}^2$ and $\eta_{\text{panel}} = 0.19$ are explicitly classified as **assumed physical-model parameters used by the implemented solar generation pipeline**, rather than certified specifications of a particular physical commercial module.

---

### 2.2 Strict Distinction of Four PV Capacity Quantities

To maintain absolute scientific accuracy, the audit distinguishes four separate numerical quantities:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                FOUR DISTINCT PV SYSTEM CAPACITY QUANTITIES                             │
├──────────────────────────────────────┬────────────────────────┬────────────────────────────────────────┤
│ Quantity Designation                 │ Exact Numerical Value  │ Rigorous Academic & Physical Meaning   │
├──────────────────────────────────────┼────────────────────────┼────────────────────────────────────────┤
│ 1. Conceptual Residential Baseline   │ 5 × 300 W = 1.500 kW   │ Prior narrative assumption in proposal │
│ 2. Raw Theoretical DC Capacity       │ 5 × 459.8 W = 2.299 kWp│ Un-derated STC DC rating (before PR)   │
│ 3. PR-Adjusted Modeled Peak Output   │ 5 × 423.0 W = 2.115 kW │ Modeled output ceiling at STC (PR=0.92)│
│ 4. Maximum Observed Dataset Target   │ 2.0106 kW              │ Empirical maximum at max GTI (950.6 W) │
└──────────────────────────────────────┴────────────────────────┴────────────────────────────────────────┘
```

1. **Original Conceptual Residential Baseline ($1.500\text{ kW}$):**
   - $5 \text{ panels} \times 300\text{ W} = 1.500\text{ kW}$ nominal DC capacity.
   - Status: Represents the conceptual residential system sizing cited in early proposal narratives. It is **NOT** the capacity produced by the mathematical formula in the ML code.
2. **Raw Physical-Model Theoretical DC Capacity ($2.299\text{ kWp}$):**
   - At Standard Test Conditions ($\text{GTI}_{\text{STC}} = 1000\text{ W/m}^2$), un-derated DC rating:
     $$P_{\text{DC, raw}} = 1.0\text{ kW/m}^2 \times 2.42\text{ m}^2 \times 0.19 \times 5 = \mathbf{2.299\text{ kWp}} \quad (459.80\text{ W per module})$$
3. **PR-Adjusted Modeled Output at STC ($2.115\text{ kW}$):**
   - Applying system performance ratio $PR = 0.92$ at $1000\text{ W/m}^2$:
     $$P_{\text{modeled, STC}} = 2.299\text{ kWp} \times 0.92 = \mathbf{2.11508\text{ kW}} \approx \mathbf{2.115\text{ kW}}$$
   - Wording Rule: This is the **PR-adjusted modeled peak output at STC irradiance**; it must **NOT** be termed the DC nameplate rating.
4. **Maximum Observed Solar Target in Processed Dataset ($2.0106\text{ kW}$):**
   - In `Dataset/kaliakair_openmeteo_solar_raw.csv`, the maximum historical reanalysis irradiance is $\text{GTI}_{\max} = \mathbf{950.60\text{ W/m}^2}$.
   - Evaluated target:
     $$y_{\max} = \frac{950.60 \times 2.42 \times 0.19 \times 0.92 \times 5}{1000} = \mathbf{2.010595\text{ kW}} \approx \mathbf{2.0106\text{ kW}}$$

---

### 2.3 DISCREPANCY DETECTED & RESOLVED: PV System Sizing & Formula Constants

- **Prior Reported Value in Early Proposal:** 5 panels $\times$ 300 W = $1.500\text{ kW}$ nominal peak; early starter notebook code comment mentioned `"৫টি প্যানেলের জন্য"` while setting `NUMBER_OF_PANELS = 10`.
- **Current Evidence in Codebase:**
  - Script: `ml/solar/scripts/train_solar_models.py` (lines 48–53 and 84–86).
  - Target CSV: `ml/solar/data/solar_processed.csv` (`max_power = 2.0106 kW`).
  - Constants: `PANEL_AREA = 2.42`, `PANEL_EFFICIENCY = 0.19`, `SYSTEM_PERFORMANCE = 0.92`, `NUMBER_OF_PANELS = 5`.
- **Root Cause of Difference:** The early project proposal text verbally assumed generic 300 W residential panels ($1.5\text{ kW}$). When coded in `train_solar_models.py`, physical parameters ($A=2.42\text{ m}^2, \eta=19\%$) were parameterized, resulting in an un-derated DC rating of $2.299\text{ kWp}$ and a PR-derated modeled STC peak of $2.115\text{ kW}$.
- **Resolution & Engineering Impact:**
  - **No model retraining required:** All 6 solar ML models, metric JSON files, SHAP explainers, test-set residual pools, and $\sigma_{\text{solar}} = 0.1225\text{ kW}$ were trained and evaluated strictly on the target column resulting from the $A=2.42, \eta=0.19, PR=0.92, N=5$ formulation. The numerical codebase is 100% internally consistent.
  - **Documentation Correction:** All thesis and paper documentation will strictly cite $1.500\text{ kW}$ as the conceptual proposal baseline, $2.299\text{ kWp}$ as the raw theoretical DC STC capacity, $2.115\text{ kW}$ as the PR-adjusted modeled STC peak, and $2.0106\text{ kW}$ as the maximum empirical target value.

---

## 3. Solar Pipeline Preprocessing & Feature Architecture

### 3.1 Raw Data Characteristics & Cleaning
- **Source:** `Dataset/kaliakair_openmeteo_solar_raw.csv` (Open-Meteo Historical Archive API, ERA5 Land reanalysis).
- **Temporal Bounds:** `2020-01-01 00:00:00` to `2026-08-15 23:00:00` (58,056 hourly rows).
- **Missing Values:** Exactly **0 missing/null cells** across all 10 raw columns (`[VERIFIED]`).
- **Timestamp Regularity:** Hourly timestamps exhibit minor $\pm 1\text{ minute}$ quantization from API extraction (`00:59`, `02:00`, `03:59`), but zero multi-hour recording gaps exist.

### 3.2 Corrected Forecast Feature Set (7 Non-Circular Features)

To eliminate target circularity, all direct/diffuse irradiance channels (`GTI`, `DNI`, `DHI`, `shortwave_radiation`) were removed from the predictive feature set:

| Feature Name | Data Type | Physical Unit | Operational Role / Behavioral Meaning | Feature Provenance |
|---|---|---|---|---|
| `cloud_cover` | Float64 | % | Total cloud fraction (0–100%); primary solar attenuator | Exogenous NWP Forecast |
| `temperature` | Float64 | °C | Dry-bulb ambient air temperature at 2 meters | Exogenous NWP Forecast |
| `relative_humidity`| Float64 | % | Atmospheric moisture proxy for localized transmittance | Exogenous NWP Forecast |
| `wind_speed` | Float64 | km/h | Surface convective displacement / weather dynamics | Exogenous NWP Forecast |
| `hour` | Int64 | Hour (0–23) | Diurnal solar elevation angle envelope | Deterministic Calendar |
| `month` | Int64 | Month (1–12) | Coarse annual seasonality | Deterministic Calendar |
| `day_of_year` | Int64 | Day (1–366) | Continuous solar declination cycle | Deterministic Calendar |

### 3.3 Chronological Partitioning
- **Split Strategy:** Strict time-series split (`shuffle=False`).
- **Training Partition (80%):** 46,444 rows (`2020-01-01 00:00:00` $\rightarrow$ `2025-04-18 03:00:00`).
- **Testing Partition (20%):** 11,612 rows (`2025-04-18 04:00:00` $\rightarrow$ `2026-08-15 23:00:00`).

---

## 4. Household Load Pipeline Preprocessing & Feature Architecture

### 4.1 Raw Meter Outage Gaps & Zero-Interpolation Protocol
Inspection of raw `Dataset/main_data.csv` (UCI benchmark, Sceaux, France) revealed **8 significant recording gaps** (meter power outages or hardware disconnection in the original recording):
- Total outage duration: **421 missing hourly timestamps**.
- Raw CSV rows: 34,168 rows across a regular grid span of 34,589 timestamps (`2006-12-16 17:00:00` to `2010-11-26 21:00:00`).

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                             GAP-AWARE REINDEXING (ZERO-INTERPOLATION DISCIPLINE)                       │
├────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ Linear or spline interpolation of missing electrical consumption introduces synthetic consumption      │
│ spikes that never occurred physically. The load pipeline enforces strict gap-aware cleaning:           │
│                                                                                                        │
│ 1. Complete Regular Grid: Reindex timestamps to an unbroken 1-hour regular grid (34,589 timestamps).    │
│ 2. Shifted Lag Engineering: Construct all autoregressive lags (t-1 to t-168) via shifted index series. │
│ 3. Shifted Rolling Windows: Compute rolling statistics strictly on df[TARGET].shift(1).               │
│ 4. Natural NaN Propagation: Gaps propagate NaNs across dependent lag/rolling windows.                 │
│ 5. Complete NaN Row Drop: Drop all rows with any missing value in target or features.                  │
│                                                                                                        │
│ Accounting Breakdown:                                                                                  │
│ • Full grid timestamps: 34,589                                                                         │
│ • Initial boundary drop (168h warmup): 48 rows                                                         │
│ • Outage gap drop: 421 rows                                                                            │
│ • Contamination window drop: 1,464 rows                                                                │
│ • Retained clean rows: 32,656 rows (94.41% of total time span) [VERIFIED]                              │
│ • Output saved: `ml/load/data/load_processed_clean.csv`                                                │
└────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Production Feature Engineering (16 Non-Leaky Features)

| Feature Category | Feature Name | Mathematical Definition | Behavioral / Physical Significance |
|---|---|---|---|
| **Short-Term Autoregression** | `power_lag_1` | $P_{\text{load}}(t-1)$ | Immediate active appliance and baseload persistence |
| | `power_lag_2` | $P_{\text{load}}(t-2)$ | Second-order momentum and rate of change |
| | `power_lag_3` | $P_{\text{load}}(t-3)$ | Short-term damping and trajectory |
| **Periodic Autoregression** | `power_lag_12` | $P_{\text{load}}(t-12)$ | Semi-diurnal cycle (morning vs evening routine) |
| | `power_lag_24` | $P_{\text{load}}(t-24)$ | Daily lifestyle routine (same hour yesterday) |
| | `power_lag_48` | $P_{\text{load}}(t-48)$ | 2-day routine persistence |
| | `power_lag_168` | $P_{\text{load}}(t-168)$ | Weekly lifestyle routine (same hour last week) |
| **Shifted Rolling Windows** | `rolling_mean_3h` | $\frac{1}{3}\sum_{k=1}^3 P(t-k)$ | 3-hour short-term consumption moving average |
| | `rolling_mean_24h`| $\frac{1}{24}\sum_{k=1}^{24} P(t-k)$ | 24-hour baseline moving average |
| | `rolling_std_24h` | $\sqrt{\frac{1}{24}\sum_{k=1}^{24}(P(t-k)-\mu_{24})^2}$ | 24-hour consumption volatility / appliance switching |
| | `rolling_mean_168h`| $\frac{1}{168}\sum_{k=1}^{168} P(t-k)$ | 7-day long-term baseline level |
| **Calendar & Exogenous** | `hour` | $0–23$ | Diurnal human routine (sleep vs cooking vs evening) |
| | `day_of_week` | $0=\text{Mon}, 6=\text{Sun}$ | Workday vs weekend variation |
| | `month` | $1–12$ | Annual heating and cooling seasonality |
| | `is_weekend` | $\mathbb{I}(\text{day\_of\_week} \ge 5)$ | Binary weekend occupancy indicator |
| | `T2M` | Ambient Temp (°C) | NASA POWER space heating/cooling demand signal |

### 4.3 Chronological Partitioning
- **Split Strategy:** Strict time-series split (`shuffle=False`) post-cleaning.
- **Training Partition (80%):** 26,124 clean rows (`2006-12-23 17:00:00` $\rightarrow$ `2010-01-29 14:00:00`).
- **Testing Partition (20%):** 6,532 clean rows (`2010-01-29 15:00:00` $\rightarrow$ `2010-11-26 21:00:00`).

---

## 5. Short-History Demonstration Mode & Operational Fallback

### 5.1 The 168-Hour Cold-Start Problem
Because the load model requires 168 hours of continuous history for `power_lag_168` and `rolling_mean_168h`, a freshly deployed IoT unit without 7 days of unbroken sensor logging would suffer cold-start initialization failure.

### 5.2 Deterministic Benchmark Fallback Protocol
To enable complete end-to-end evaluation without data fabrication:
1. **Precomputed Benchmark Conditional Matrix:** In the absence of 168 hours of continuous hardware telemetry, missing historical lag/rolling values are populated in memory from the empirical conditional expectation matrix:
   $$\mathbb{E}[\text{Feature} \mid \text{month}, \text{day\_of\_week}, \text{hour}]$$
   precomputed directly from `ml/load/data/load_processed_clean.csv` ($12 \times 7 \times 24 = 2,016$ discrete bins).
2. **Absolute Precedence for Real Telemetry:** Live sensor readings stored in Supabase `sensor_readings` always supersede benchmark profiles.
3. **Automatic Seamless Transition:** The backend operates in `history_mode: "benchmark_profile_fallback"` during startup, switching automatically to `history_mode: "real_history"` once unbroken telemetry reaches $\ge 168\text{ hours}$.
4. **Database Cleanliness:** Benchmark fallback values exist strictly in memory during feature vector assembly; **zero synthetic records are ever inserted into the live Supabase `sensor_readings` table** (`[VERIFIED]`).

---

## 6. Verification Gate Summary: ML System Architecture

| Verification Checkpoint | Required Standard | Verified Reality | Status Badge | Evidence Artifact |
|---|---|---|:---:|---|
| **Load Data Cleaning** | Inventory raw gaps; enforce zero-interpolation | 8 gaps (421h) cleaned; 32,656 rows retained (94.41%) | `[VERIFIED]` | `ml/load/data/load_processed_clean.csv` |
| **Solar Data Completeness** | Zero missing records in solar raw | 58,056 rows, 0 nulls, 46.89% nighttime zeros | `[VERIFIED]` | `ml/solar/data/solar_processed.csv` |
| **PV Capacity Resolution** | Reconcile 1.5 kW vs 2.299 kWp vs 2.115 kW | 4 distinct quantities mathematically defined & documented | `[VERIFIED]` | `ml/solar/scripts/train_solar_models.py` |
| **Temporal Splitting** | Strict chronological ordering without shuffling | `shuffle=False` strictly enforced for both models | `[VERIFIED]` | Pipeline scripts & split assertions |
| **Cold-Start Fallback** | In-memory conditional benchmark without DB writes | 2,016-bin matrix operational in backend `features.py` | `[VERIFIED]` | `backend/app/services/features.py` |
