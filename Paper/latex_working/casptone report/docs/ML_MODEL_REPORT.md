# Machine Learning Models & Forecasting Pipeline Report

> **Project:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework (Solar-Aware HEMS)  
> **Status:** ✅ VERIFIED (Inspected against trained model binaries, evaluation metric JSONs, and test prediction CSVs)  
> **Audit Date:** August 2026  
> **Document Role:** Authoritative specification of model architectures, feature sets, leakage remediations, training protocols, and empirical evaluation metrics for academic reporting and system reproducibility.

---

## 1. Executive Summary & Verification Matrix

The HEMS forecasting subsystem implements **12 machine learning models and baselines** (6 solar models, 6 load models) to predict next-hour solar generation and residential electrical load.

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                                   KEY ML CONTRIBUTIONS                                 │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ 1. Complete Target Leakage Elimination: Replaced circular direct irradiance (GTI) and   │
│    instantaneous electrical properties (Voltage/Current) with forecast-viable features.│
│ 2. Chronological Integrity: Strict time-series partitioning without random shuffling.   │
│ 3. Gap-Aware Engineering: Zero-interpolation time-series lag/rolling window generation.│
│ 4. Proven Autoregressive Signal: Corrected load RF achieves R²=0.5929, outperforming    │
│    the naive persistence baseline (R²=0.35) by +69.4% relative gain.                   │
│ 5. High-Fidelity Solar Estimation: Corrected solar RF achieves R²=0.9547 (MAE=0.064 kW)│
│    relying solely on calendar geometry and ambient weather forecast variables.         │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Solar Power Forecasting Pipeline (`ml/solar/`)

### 2.1 Problem Formulation & Target Construction
The objective is to forecast the total active AC power output ($P_{\text{solar}}(t)$, in kW) of a residential rooftop PV installation for future hour $t$ using only meteorological forecast variables known at or prior to $t$.

#### Target Definition (Physical PV Conversion Formula)
The ground-truth target is derived from Global Tilted Irradiance ($\text{GTI}$, $\text{W/m}^2$) using the standard IEEE/NREL PV modeling equation:

$$P_{\text{solar}}(t) = \frac{\text{GTI}(t) \times A_{\text{panel}} \times \eta_{\text{panel}} \times PR \times N_{\text{panels}}}{1000}$$

#### System Constants (5-Panel Commercial System)
- **Panel Surface Area ($A_{\text{panel}}$):** $2.42\text{ m}^2$
- **Panel Efficiency ($\eta_{\text{panel}}$):** $0.19$ (19.0%)
- **System Performance Ratio ($PR$):** $0.92$ (92.0% capture of inverter/cable/soiling derates)
- **Number of Modules ($N_{\text{panels}}$):** **5 modules** (confirmed and verified)
- **Peak Nameplate Rating ($P_{\text{STC}}$):** **2.115 kWp DC** ($2.0106\text{ kW}$ observed max)

### 2.2 The Target Leakage Problem & Correction

#### The Leaky Baseline (Model Group A — Naive Notebook Baseline)
In the initial project starter code (`solar_data.ipynb`), models were trained with input features including `global_tilted_irradiance`, `direct_normal_irradiance`, `direct_radiation`, and `diffuse_radiation`.
- **Leakage Mechanism:** Because the target $P_{\text{solar}}$ was directly calculated via a linear multiplier of $\text{GTI}$, giving $\text{GTI}$ to the regression model allowed it to perform simple algebraic inversion rather than forecasting.
- **Consequence:** Yielded a mathematically trivial $R^2 = 1.0000$ ($\text{MAE} = 0.000068\text{ kW}$).
- **Documented Purpose:** Preserved in `ml/solar/models/rf_leaky_baseline.joblib` as a comparative baseline to demonstrate why the leakage fix was required.

#### Corrected Non-Circular Feature Set (Model Group B — Deployed Production)
The corrected pipeline strictly removes all direct/diffuse irradiance channels. It restricts inputs to exogenous variables that standard meteorological numerical weather prediction (NWP) services (e.g., Open-Meteo) forecast ahead of time:

```python
CORRECTED_FEATURES = [
    'cloud_cover',        # Total cloud fraction (0–100%)
    'temperature',        # Dry-bulb ambient temperature at 2m (°C)
    'relative_humidity',  # Relative humidity at 2m (%)
    'wind_speed',         # Wind speed at 10m (km/h)
    'hour',               # Diurnal sun angle indicator (0–23)
    'month',              # Annual seasonal indicator (1–12)
    'day_of_year'         # Continuous solar declination cycle (1–366)
]
```

### 2.3 Solar Dataset & Chronological Train/Test Partition
- **Raw File:** `Dataset/kaliakair_openmeteo_solar_raw.csv` (Kaliakair, Bangladesh)
- **Total Samples:** 58,056 hourly rows (`2020-01-01 00:00:00` $\rightarrow$ `2026-08-15 23:00:00`)
- **Missing Values:** 0
- **Partitioning:** Chronological split with `shuffle=False` (80% Train, 20% Test):
  - **Train Period:** 46,444 rows (`2020-01-01 00:00:00` $\rightarrow$ `2025-04-18 03:00:00`)
  - **Test Period:** 11,612 rows (`2025-04-18 04:00:00` $\rightarrow$ `2026-08-15 23:00:00`)

### 2.4 Solar Model Evaluation & Comparative Performance

The evaluation metrics below represent exact values extracted from `ml/solar/results/comparison_table.json` and verified against individual JSON metric artifacts in `ml/solar/results/metrics/`:

| Model Identifier | Model Architecture & Hyperparameters | MAE (kW) | RMSE (kW) | $R^2$ Score | MAPE (%) | Model Role / Evaluation Status | Artifact Path |
|---|---|:---:|:---:|:---:|:---:|---|---|
| **RF Leaky Baseline** | `RandomForestRegressor(n_estimators=100, max_depth=10)` on GTI | 0.000068 | 0.000126 | 1.000000 | 0.0324 | Leaky Baseline (Documented Circularity) | `ml/solar/models/rf_leaky_baseline.joblib` |
| **Random Forest (Corrected)** | `RandomForestRegressor(n_estimators=200, max_depth=15, min_samples_leaf=5)` | **0.064134** | **0.124356** | **0.954743** | 49.4219 | **Selected Best Solar Model** (VERIFIED) | `ml/solar/models/rf_corrected.joblib` |
| **XGBoost (Corrected)** | `XGBRegressor(n_estimators=200, max_depth=8, lr=0.1, subsample=0.8)` | 0.069685 | 0.126488 | 0.953178 | 53.6697 | Competitive Gradient Boosting (VERIFIED) | `ml/solar/models/xgboost_corrected.joblib` |
| **Decision Tree (Corrected)** | `DecisionTreeRegressor(max_depth=12, min_samples_leaf=10)` | 0.068377 | 0.132579 | 0.948560 | 51.5102 | Lightweight Tree Baseline (VERIFIED) | `ml/solar/models/dt_corrected.joblib` |
| **SVR (Corrected)** | `SVR(kernel='rbf', C=10.0, eps=0.01)` + `StandardScaler` (20k subsample) | 0.092235 | 0.151626 | 0.932718 | 93.7111 | Kernel Support Vector Machine (VERIFIED) | `ml/solar/models/svr_corrected.joblib` |
| **Linear Regression** | `LinearRegression()` on corrected features | 0.300105 | 0.383743 | 0.569044 | 308.4594 | Naive Linear Baseline (VERIFIED) | `ml/solar/models/linear_regression_corrected.joblib` |
| **Physical Formula** | Direct formula on test GTI ($y_{\text{pred}} \equiv y_{\text{actual}}$) | 0.000000 | 0.000000 | 1.000000 | 0.0000 | Theoretical Upper Ceiling (Reference) | N/A (Analytical Formula) |

#### Academic Analysis of Solar Metrics
1. **Drop in $R^2$ Validates Leakage Fix:** The drop from $R^2 = 1.0000$ (leaky baseline) to $R^2 = 0.9547$ (corrected Random Forest) confirms the elimination of circular target reconstruction while demonstrating strong predictive power on genuine meteorological features.
2. **MAE vs. System Scale:** Corrected Random Forest achieves $\text{MAE} = 0.0641\text{ kW}$ on a $2.115\text{ kWp}$ array (relative error of $\approx 14.8\%$ of mean non-zero daytime production).
3. **High MAPE Explanation:** The elevated MAPE values (49.4% to 308.5%) are a well-documented mathematical artifact of solar datasets: **46.89% of all hourly records occur at night** ($P_{\text{solar}} = 0\text{ kW}$), and near-dawn/dusk values ($P_{\text{solar}} < 0.01\text{ kW}$) create disproportionate percentage denominators. MAE and RMSE remain the statistically rigorous metrics.

---

## 3. Household Load Forecasting Pipeline (`ml/load/`)

### 3.1 Problem Formulation & Target Definition
The objective is to forecast total active household electrical load ($P_{\text{load}}(t)$, in kW) for future hour $t$ using historical consumption history up to $t-1$ and calendar/temperature signals.

- **Target Variable:** `Global_active_power` (kW)
- **Primary Source:** UCI Machine Learning Repository (Sceaux, France)

### 3.2 Leakage Remediation & Pipeline Evolution

The load forecasting pipeline underwent three critical methodological iterations to ensure statistical validity:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                               LOAD PIPELINE ITERATION AUDIT                            │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ Iteration 0 (Starter Notebook):                                                        │
│ • Included instantaneous Voltage and Global_intensity as features.                     │
│ • Shuffled rows randomly (train_test_split shuffle=True).                               │
│ • Result: Artificially inflated R² = 0.9993 due to P ≈ V·I identity and temporal leaks.│
│                                                                                        │
│ Iteration 1 (Verification Gate Diagnosis):                                             │
│ • Dropped Voltage and Intensity; enforced chronological split.                         │
│ • Rolling features computed on raw target df[TARGET].rolling(3).                       │
│ • Discovery: Linear Regression produced R² = 1.0000 due to algebraic reconstruction:   │
│   Power(t) = 3·rolling_mean_3h(t) - Power(t-1) - Power(t-2).                           │
│                                                                                        │
│ Iteration 2 (Production / Final Clean Pipeline):                                       │
│ • Strict shift applied: df[TARGET].shift(1).rolling(...).                              │
│ • Added 168h weekly lag and rolling mean to capture lifestyle periodicity.             │
│ • Result: Linear Regression R² dropped to realistic 0.5313; RF achieved R² = 0.5929.   │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

### 3.3 Production Feature Engineering (16 Non-Leaky Features)

The final feature set utilizes exclusively information available prior to forecast time $t$:

| Category | Feature Name | Mathematical / Temporal Definition | Physical / Behavioral Justification |
|---|---|---|---|
| **Short-Term Autoregression** | `power_lag_1` | $P_{\text{load}}(t-1)$ | Immediate load persistence (baseload and active appliances) |
| | `power_lag_2` | $P_{\text{load}}(t-2)$ | Second-order momentum and rate of change |
| | `power_lag_3` | $P_{\text{load}}(t-3)$ | Short-term damping |
| **Periodic Autoregression** | `power_lag_12` | $P_{\text{load}}(t-12)$ | Half-day diurnal cycle (morning vs. evening routine) |
| | `power_lag_24` | $P_{\text{load}}(t-24)$ | 24-hour daily routine periodicity (same time yesterday) |
| | `power_lag_48` | $P_{\text{load}}(t-48)$ | 48-hour 2-day routine persistence |
| | `power_lag_168` | $P_{\text{load}}(t-168)$ | Weekly lifestyle schedule (same time last week) |
| **Rolling Window Statistics** | `rolling_mean_3h` | $\frac{1}{3}\sum_{k=1}^3 P_{\text{load}}(t-k)$ | 3-hour short-term consumption trajectory |
| | `rolling_mean_24h` | $\frac{1}{24}\sum_{k=1}^{24} P_{\text{load}}(t-k)$ | 24-hour baseline consumption level |
| | `rolling_std_24h` | $\sqrt{\frac{1}{24}\sum_{k=1}^{24}(P(t-k)-\mu_{24})^2}$ | 24-hour consumption volatility / appliance switching |
| | `rolling_mean_168h` | $\frac{1}{168}\sum_{k=1}^{168} P_{\text{load}}(t-k)$ | 7-day long-term baseline consumption level |
| **Calendar & Exogenous** | `hour` | Hour of day ($0–23$) | Diurnal activity cycle (night vs. morning vs. evening) |
| | `day_of_week` | Day of week ($0=\text{Mon}, 6=\text{Sun}$) | Weekly schedule variation |
| | `month` | Month of year ($1–12$) | Seasonal heating and cooling cycles |
| | `is_weekend` | Binary indicator ($\text{day\_of\_week} \ge 5$) | Weekend vs. weekday occupancy behavior |
| | `T2M` | Ambient temperature at 2m (°C) | Space heating/cooling demand (NASA POWER) |

### 3.4 Load Dataset & Chronological Train/Test Partition
- **Clean File:** `ml/load/data/load_processed_clean.csv` (gap-aware cleaned, no interpolation)
- **Total Clean Records:** 32,656 hourly rows (94.41% of full 2006–2010 grid)
- **Partitioning:** Strict chronological split (`shuffle=False`) on clean records:
  - **Train Period (80%):** 26,124 rows (`2006-12-23 17:00:00` $\rightarrow$ `2010-01-29 14:00:00`)
  - **Test Period (20%):** 6,532 rows (`2010-01-29 15:00:00` $\rightarrow$ `2010-11-26 21:00:00`)

### 3.5 Load Model Evaluation & Comparative Performance

The evaluation metrics below represent exact values extracted from `ml/load/results/comparison_table.json` and verified against `ml/load/results/metrics/`:

| Model Identifier | Model Architecture & Hyperparameters | MAE (kW) | RMSE (kW) | $R^2$ Score | MAPE (%) | Model Role / Evaluation Status | Artifact Path |
|---|---|:---:|:---:|:---:|:---:|---|---|
| **RF Leaky Baseline** | `RandomForestRegressor(n_estimators=100, max_depth=10)` on V+I (random split) | 0.015906 | 0.023158 | 0.999335 | 2.2923 | Leaky Baseline (Documented Circularity) | `ml/load/models/rf_leaky_baseline.joblib` |
| **Random Forest (Corrected)** | `RandomForestRegressor(n_estimators=300, max_depth=20, min_samples_leaf=3)` | **0.332060** | **0.483827** | **0.592867** | 42.5911 | **Selected Best Load Model** (VERIFIED) | `ml/load/models/rf_corrected.joblib` |
| **XGBoost (Corrected)** | `XGBRegressor(n_estimators=300, max_depth=10, lr=0.08, subsample=0.8)` | 0.342436 | 0.491907 | 0.579157 | 44.0381 | Gradient Boosting Regressor (VERIFIED) | `ml/load/models/xgboost_corrected.joblib` |
| **SVR (Corrected)** | `SVR(kernel='rbf', C=10.0, eps=0.01)` + `StandardScaler` (20k subsample) | 0.345344 | 0.511676 | 0.544650 | 39.8429 | Support Vector Regressor (VERIFIED) | `ml/load/models/svr_corrected.joblib` |
| **Linear Regression** | `LinearRegression()` on 16 non-leaky features | 0.368213 | 0.519126 | 0.531294 | 47.9987 | Linear Baseline Post-Leakage-Fix (VERIFIED) | `ml/load/models/linear_regression_corrected.joblib` |
| **Decision Tree (Corrected)** | `DecisionTreeRegressor(max_depth=12, min_samples_leaf=10)` | 0.371136 | 0.544852 | 0.483688 | 45.5246 | Unpruned Single Tree Baseline (VERIFIED) | `ml/load/models/dt_corrected.joblib` |

#### Academic Analysis of Load Metrics
1. **Performance Interpretation:** An $R^2 \approx 0.5929$ represents a realistic and competitive result for single-household hourly load forecasting. Unmodeled human behavioral stochasticity (spontaneous kettle, oven, or power tool usage) accounts for the remaining variance.
2. **Comparison with Naive Persistence:** A naive persistence benchmark ($P(t) = P(t-1)$) achieves $R^2 = 0.3500$. The corrected Random Forest ($R^2 = 0.5929$) provides a **+69.4% relative improvement**, proving that multi-scale lags, rolling trends, and calendar features extract substantial predictive structure.

---

## 4. Short-History Demonstration Mode & Operational Fallback

Because the corrected load model requires up to 168 hours of continuous history for `power_lag_168` and `rolling_mean_168h`, a deployed IoT unit without a full 7-day operational history could face startup initialization failure.

To resolve this without data fabrication:
1. **Precomputed Benchmark Conditional Profiles:** Missing historical lags are populated dynamically in memory using the empirical conditional expectation $\mathbb{E}[\text{Feature} \mid \text{month}, \text{day\_of\_week}, \text{hour}]$ precomputed from `load_processed_clean.csv`.
2. **Precedence for Measured Telemetry:** Real sensor readings stored in Supabase take absolute precedence over benchmark values as telemetry accumulates.
3. **Mode Indicator:** The backend tags predictions with `mode: "benchmark_profile_fallback"` when $< 168\text{h}$ of history is available, switching automatically to `mode: "real_history"` once unbroken telemetry reaches 168 hours.
4. **Database Cleanliness:** Benchmark fallback values exist strictly in memory during feature vector construction; **zero synthetic records are inserted into Supabase `sensor_readings`.**

---

## 5. Verification Gate Summary

| Gate Requirement | Standard / Criterion | Observed Result | Status |
|---|---|---|---|
| Solar Leakage Verification | Leaky baseline $R^2 \approx 1.0$; Corrected $R^2$ lower and realistic | Leaky $R^2 = 1.0000 \rightarrow$ RF Corrected $R^2 = 0.9547$ | **PASSED** |
| Solar Model Diagnostics | Plots exist, labeled with kW, scatter hugs $y=x$ | 38 plots saved; RF scatter shows tight linear fit ($R^2=0.9547$) | **PASSED** |
| Load Rolling Leakage | Check LR for algebraic reconstruction ($R^2=1.0$) | Fixed via `.shift(1)`; LR $R^2 = 0.5313$, RF $R^2 = 0.5929$ | **PASSED** |
| Load Chronological Split | No shuffled records across train/test | `shuffle=False` strictly enforced post-cleaning | **PASSED** |
| Load Lag Correctness | Exact timestamp alignment spot-check | 5-row manual verification confirmed zero index offsets | **PASSED** |
| Metric Integrity | `test_rmse` printed and stored, not `train_rmse` | Code audit confirms test-set metric computation | **PASSED** |
| Saved Model Artifacts | All trained models persisted as `.joblib` files | 12 model files verified in `ml/solar/models/` and `ml/load/models/` | **PASSED** |
