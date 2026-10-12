# Data Provenance and Dataset Audit Report

> **Project:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework (Solar-Aware HEMS)  
> **Status:** ✅ VERIFIED (Inspected against raw data, processed pipelines, and metadata)  
> **Audit Date:** August 2026  
> **Document Role:** Authoritative record of all datasets, physical formulas, preprocessing steps, and geographical/temporal disclosures for capstone thesis and journal publication.

---

## Executive Summary & Provenance Disclosure

This document provides a comprehensive technical audit of all data sources used to train, evaluate, and backtest the machine learning models and risk quantification modules in this project.

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                               CRITICAL RESEARCH DISCLOSURE                             │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ The household load dataset and the solar meteorological dataset are NOT geographically │
│ or temporally co-located:                                                              │
│                                                                                        │
│ 1. Household Load: Sceaux, France (48.78°N, 2.29°E) — Dec 2006 to Nov 2010             │
│ 2. Solar Weather:  Kaliakair, Bangladesh (24.07°N, 90.22°E) — Jan 2020 to Aug 2026     │
│                                                                                        │
│ These datasets are NEVER presented as a synchronized real-world joint measurement.     │
│ In this research prototype, their combination serves strictly as a SYNTHETIC METHOD-   │
│ OLOGY VALIDATION of the risk-aware scheduling framework via (hour, month) alignment.   │
│ Independent physical validation is conducted via dedicated ESP32 hardware telemetry.  │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 1. Master Dataset Inventory

| Dataset Identifier | File Path | Source Organization | Geographic Location | Time Span | Sampling Frequency | Raw Record Count | Clean/Processed Count | Provenance Type |
|---|---|---|---|---|---|---|---|---|
| **Household Electrical Load** | `Dataset/main_data.csv` | UCI Machine Learning Repository / EDF / NASA POWER | Sceaux, Île-de-France, France ($48.78^\circ\text{N}, 2.29^\circ\text{E}$) | Dec 16, 2006 – Nov 26, 2010 (3.95 years) | 1-minute raw $\rightarrow$ 1-hour processed | 34,168 hourly rows | 32,656 hourly clean rows (94.4%) | Historical Meter Observation + Merged Reanalysis Weather |
| **Solar & Meteorological** | `Dataset/kaliakair_openmeteo_solar_raw.csv` | Open-Meteo Historical / Archive API (ERA5 / ERA5-Land Reanalysis) | Kaliakair, Gazipur, Bangladesh ($24.07^\circ\text{N}, 90.22^\circ\text{E}$) | Jan 1, 2020 – Aug 15, 2026 (6.62 years) | 1-hour | 58,058 rows (58,056 data rows) | 58,056 rows (100% complete) | Historical Reanalysis (Not Live Forecast) |

---

## 2. Household Electrical Load Dataset (`Dataset/main_data.csv`)

### 2.1 Origin and Physical Setting
- **Original Source:** UCI "Individual Household Electric Power Consumption" benchmark dataset.
- **Physical Installation:** A single residential home located in Sceaux (suburb of Paris), France.
- **Data Capture:** Sub-metered electrical feeds measured every minute by Électricité de France (EDF).
- **Hourly Aggregation:** Average hourly electrical power consumption merged with historical meteorological parameters from NASA Prediction of Worldwide Energy Resources (POWER).

### 2.2 Schema and Attribute Definition

| Column Name | Data Type | Physical Unit | Description | Role in Pipeline | Provenance Note |
|---|---|---|---|---|---|
| `DateTime` | String $\rightarrow$ Datetime | UTC / CET | Timestamp (`MM/DD/YYYY HH:MM`) | Primary temporal index | Continental European Time |
| `Global_active_power` | Float64 | kW | Total active electrical power consumed by household | **Target Variable ($y$)** | Hourly mean of 1-minute measurements |
| `Global_reactive_power` | Float64 | kvar | Total reactive electrical power consumed | Discarded | Not future-knowable |
| `Voltage` | Float64 | V | Average terminal voltage | **Leaky Baseline Only** | Dropped in corrected model |
| `Global_intensity` | Float64 | A | Average current intensity | **Leaky Baseline Only** | Dropped in corrected model ($P \approx V \cdot I$) |
| `Sub_metering_1` | Float64 | Wh | Active energy: Kitchen (dishwasher, microwave) | Discarded | Not available at aggregated forecast time |
| `Sub_metering_2` | Float64 | Wh | Active energy: Laundry (washing machine, dryer) | Discarded | Not available at aggregated forecast time |
| `Sub_metering_3` | Float64 | Wh | Active energy: Climate control (electric water heater, AC) | Discarded | Sub-load detail |
| `YEAR` | Int64 | Year | Calendar year (2006–2010) | Temporal indexing | Metadata |
| `MO` | Int64 | Month | Calendar month (1–12) | Calendar feature (`month`) | Cyclic seasonality |
| `DY` | Int64 | Day | Calendar day of month (1–31) | Temporal indexing | Metadata |
| `HR` | Int64 | Hour | Hour of day (0–23) | Calendar feature (`hour`) | Diurnal cycle |
| `T2M` | Float64 | °C | Air temperature at 2 meters above ground | Exogenous feature (`T2M`) | NASA POWER Reanalysis (Same-timestamp) |
| `QV2M` | Float64 | g/kg | Specific humidity at 2 meters | Discarded | Exogenous meteorology |
| `WS10M` | Float64 | m/s | Wind speed at 10 meters | Discarded | Exogenous meteorology |
| `PRECTOTCORR` | Float64 | mm/day | Precipitation corrected | Discarded | Exogenous meteorology |
| `ALLSKY_SFC_UV_INDEX` | Float64 | Dimensionless | All-sky surface UV index | Discarded | Exogenous meteorology |

### 2.3 Data Integrity, Gaps, and Cleaning Protocol

#### 2.3.1 Meter Outage Gaps
Inspection of the raw hourly timestamps revealed **8 significant recording gaps** (meter power outages or hardware disconnection in the original UCI recording):
- Total missing duration: **421 missing hourly timestamps**.
- Gaps range from 2 consecutive hours to 5 consecutive days.
- Raw rows in CSV: 34,168.
- Complete hourly grid span (`2006-12-16 17:00:00` to `2010-11-26 21:00:00`): **34,589 timestamps**.

#### 2.3.2 Gap-Aware Preprocessing (Zero-Interpolation Discipline)
Because linear or spline interpolation of missing electrical load creates artificial consumption profiles that never occurred, the pipeline implements strict **gap-aware reindexing**:
1. Reindex the dataset to a complete 1-hour regular datetime grid (`df_full`).
2. Construct calendar features directly from the timestamp index.
3. Compute lag features ($\text{lag}_1, \text{lag}_2, \text{lag}_3, \text{lag}_{12}, \text{lag}_{24}, \text{lag}_{48}, \text{lag}_{168}$) via shifted series.
4. Compute rolling statistics ($\text{mean}_{3h}, \text{mean}_{24h}, \text{std}_{24h}, \text{mean}_{168h}$) strictly on `df[TARGET].shift(1)` to eliminate rolling target leakage.
5. Missing values propagate naturally as `NaN` across lag/rolling windows.
6. Drop all rows containing any `NaN` in target or feature columns.

#### 2.3.3 Data Accounting Summary
- Total grid timestamps: **34,589**
- Initial boundary rows dropped (insufficient 168h history): **48**
- Missing meter outage rows dropped: **421**
- Contamination window rows dropped (lag windows adjacent to outages): **1,464**
- **Clean rows retained:** **32,656 (94.41% of full time span)**
- Output saved: `ml/load/data/load_processed_clean.csv`

### 2.4 Train / Test Partitioning
- **Split Strategy:** Strict chronological split (`shuffle=False`) executed *after* data cleaning.
- **Training Set (80%):** 26,124 rows (`2006-12-23 17:00:00` $\rightarrow$ `2010-01-29 14:00:00`)
- **Testing Set (20%):** 6,532 rows (`2010-01-29 15:00:00` $\rightarrow$ `2010-11-26 21:00:00`)

---

## 3. Solar & Meteorological Dataset (`Dataset/kaliakair_openmeteo_solar_raw.csv`)

### 3.1 Geographic and Climatic Setting
- **Location:** Kaliakair Upazila, Gazipur District, Dhaka Division, Bangladesh.
- **Coordinates:** Latitude $24.074^\circ\text{N}$, Longitude $90.216^\circ\text{E}$, Elevation $\approx 14\text{ m}$.
- **Climate Zone:** Tropical wet and dry climate (Köppen *Aw*), characterized by distinct monsoon seasons, intense summer irradiance, and mild winter sunshine.

### 3.2 Schema and Attribute Definition

| Column Name | Data Type | Physical Unit | Description | Role in Pipeline | Provenance Type |
|---|---|---|---|---|---|
| `time` | String $\rightarrow$ Datetime | Local Time (UTC+6) | Hourly timestamp (`M/D/YYYY H:MM`) | Primary temporal index | Asia/Dhaka Local Time |
| `temperature_2m (°C)` | Float64 | °C | Dry-bulb air temperature at 2 meters | Feature (`temperature`) | Historical Reanalysis |
| `shortwave_radiation (W/m²)` | Float64 | $\text{W/m}^2$ | Global horizontal shortwave irradiance | Baseline / Target derivation | Historical Reanalysis |
| `direct_radiation (W/m²)` | Float64 | $\text{W/m}^2$ | Direct beam solar radiation on horizontal plane | Baseline / Target derivation | Historical Reanalysis |
| `diffuse_radiation (W/m²)` | Float64 | $\text{W/m}^2$ | Diffuse solar radiation on horizontal plane | Baseline / Target derivation | Historical Reanalysis |
| `direct_normal_irradiance (W/m²)` | Float64 | $\text{W/m}^2$ | Direct normal irradiance (DNI) perpendicular to rays | Baseline / Target derivation | Historical Reanalysis |
| `global_tilted_irradiance (W/m²)` | Float64 | $\text{W/m}^2$ | Total irradiance on tilted PV surface (GTI) | **Target Construction Only** | Historical Reanalysis |
| `relative_humidity_2m (%)` | Float64 | % | Relative humidity at 2 meters | Feature (`relative_humidity`) | Historical Reanalysis |
| `cloud_cover (%)` | Float64 | % | Total cloud cover fraction (0–100%) | Feature (`cloud_cover`) | Historical Reanalysis |
| `wind_speed_10m (km/h)` | Float64 | km/h | Wind speed at 10 meters | Feature (`wind_speed`) | Historical Reanalysis |

### 3.3 Target Derivation: The 5-Panel Physical System Model

In the absence of a utility-grade physical PV telemetry feed for Kaliakair spanning 6 years, the ground-truth target variable is synthesized using the standard IEEE/NREL physical photovoltaic conversion formulation:

$$\text{Solar Power (kW)} = \frac{\text{GTI} \times A_{\text{panel}} \times \eta_{\text{panel}} \times PR \times N_{\text{panels}}}{1000}$$

#### Physical Parameters & Resolution of Panel Count Inconsistency

| Parameter | Symbol | Value | Units | Verification Source / Engineering Rationale |
|---|---|---|---|---|
| Panel Surface Area | $A_{\text{panel}}$ | **2.42** | $\text{m}^2$ | Standard commercial high-efficiency 72-cell / 144-half-cell monocrystalline module ($2.279\text{ m} \times 1.134\text{ m} \approx 2.42\text{ m}^2$) |
| Panel Efficiency | $\eta_{\text{panel}}$ | **0.19** (19.0%) | Dimensionless | Nominal STC conversion efficiency for standard monocrystalline silicon |
| System Performance Ratio | $PR$ | **0.92** (92.0%) | Dimensionless | Captures inverter conversion efficiency, wiring ohmic losses, soiling, and mismatch derate |
| Number of Panels | $N_{\text{panels}}$ | **5** | Integer | **Verified:** Code comment `"৫টি প্যানেলের জন্য"` (5 panels) was reconciled with constant. Set to 5 panels. |
| **Peak System Capacity** | $P_{\text{STC}}$ | **2.115** | $\text{kWp}$ | $5 \times (2.42\text{ m}^2 \times 1000\text{ W/m}^2 \times 0.19 \times 0.92) / 1000 \approx 2.115\text{ kW}$ DC rating |

#### Target Statistics (`solar_power_kW`)
- **Total records:** 58,056 hourly rows
- **Mean Generation:** $0.4315\text{ kW}$
- **Median Generation:** $0.0000\text{ kW}$
- **Maximum Peak Generation:** $2.0106\text{ kW}$
- **Standard Deviation:** $0.5746\text{ kW}$
- **Zero-power nighttime hours:** 27,225 rows (**46.89%** of entire dataset)

### 3.4 Datetime Continuity and Formatting Artifacts
- **Temporal Span:** `2020-01-01 00:00:00` to `2026-08-15 23:00:00` (58,056 rows).
- **Interval Check:** Intervals show minor ±1 minute timestamp variations (e.g. `00:59`, `02:00`, `03:59`) resulting from Open-Meteo reanalysis API timestamp quantization.
- **Data Completeness:** Exactly **zero multi-hour data gaps** exist. Missing value count across all 10 columns is **0 (100% complete)**.

### 3.5 Train / Test Partitioning
- **Split Strategy:** Strict chronological split (`shuffle=False`).
- **Training Set (80%):** 46,444 rows (`2020-01-01 00:00:00` $\rightarrow$ `2025-04-18 03:00:00`)
- **Testing Set (20%):** 11,612 rows (`2025-04-18 04:00:00` $\rightarrow$ `2026-08-15 23:00:00`)

---

## 4. Critical Academic & Methodological Disclosures

### 4.1 Geographical and Temporal Non-Co-Location
The load data reflects a single suburban French household measured from 2006 to 2010. The solar data reflects meteorological reanalysis in rural Bangladesh from 2020 to 2026. 

**Academic Interpretation:**
1. Results on `main_data.csv` demonstrate the **statistical viability of autoregressive load forecasting** on a standard benchmark.
2. Results on `kaliakair_openmeteo_solar_raw.csv` demonstrate the **viability of non-circular meteorological solar forecasting**.
3. Combined scheduling evaluations performed in the Risk Module (`ml/risk_module/`) use a **synthetic alignment** pairing load and solar instances with identical `(hour_of_day, month)` indices to simulate diurnal and seasonal energy interactions.
4. **Physical generalization** is verified via the local ESP32 telemetry hardware case study.

### 4.2 Reanalysis vs. Live Forecast Provenance
`kaliakair_openmeteo_solar_raw.csv` was extracted from Open-Meteo's **Historical Archive API** (reanalysis based on ERA5 / ERA5-Land models), spanning over 6.6 years.
- In a live deployment, the system queries Open-Meteo's **7-Day Weather Forecast API**, which provides numerical weather predictions (NWP) issued ahead of time.
- Reanalysis data exhibits lower variance and error than live forecasts.
- **Academic Consequence:** The empirical error standard deviation $\sigma_{\text{solar}}$ estimated during backtesting represents a **theoretical lower bound** on real-world forecast uncertainty. This is explicitly factored into the Risk Module's conservative parameter selection.

### 4.3 Exogenous Temperature Feature Provenance (`T2M`)
In `main_data.csv`, `T2M` represents NASA POWER historical observed/reanalysis temperature matched at time $t$. In a real-time forecasting scenario at time $t-1$, future temperature $T2M(t)$ would be supplied by an external forecast service rather than measured ground truth. SHAP analysis confirms that `T2M` contributes only 2.28% of model attribution, ensuring that forecast noise in temperature will not significantly perturb load predictions.

---

## 5. Verification Gate Checklist & Evidence Artifacts

| Verification Item | Required Standard | Observed Reality | Status | Evidence Artifact |
|---|---|---|---|---|
| Load Data Continuity | Audit raw timestamps for gaps | 8 gaps (421h) identified; cleaned via zero-interpolation gap-aware reindex | **VERIFIED** | `ml/load/README.md`, `ml/load/data/load_processed_clean.csv` |
| Load Clean Row Retention | Retain $>90\%$ of time series | 32,656 clean rows retained (94.41%) | **VERIFIED** | `ml/load/data/load_processed_clean.csv` |
| Solar Data Completeness | Zero missing records in solar raw | 58,056 data rows, 0 nulls, continuous hourly span | **VERIFIED** | `ml/solar/README.md`, `ml/solar/data/solar_processed.csv` |
| Panel Formula Consistency | Align 5 vs 10 panel discrepancy | 5 panels confirmed ($2.115\text{ kWp}$ DC rating) across all scripts | **VERIFIED** | `ml/solar/scripts/train_solar_models.py` |
| Reanalysis Disclosure | Disclose ERA5/Archive nature | Explicitly documented as lower-bound uncertainty | **VERIFIED** | `paper_assets/limitations_and_disclosures.md` |
| Temporal Separation | No shuffled rows in splits | `shuffle=False` strictly enforced for both pipelines | **VERIFIED** | `ml/solar/scripts/train_solar_models.py`, `ml/load/scripts/train_load_models.py` |
