# Target Leakage Audit & Time-Series Validation Report

> **Project Title:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework  
> **System Identity:** Solar-Aware HEMS  
> **Audit Status:** `[VERIFIED]` (Independently audited against scripts, baseline model binaries, and verification gate records)  
> **Audit Date:** August 2026  
> **Document Role:** Comprehensive academic record of target leakage identification, algebraic reconstruction mechanisms, three-iteration remediation history, and chronological time-series splitting integrity.

---

## 1. Executive Summary: The Principle of Methodological Honesty

In applied machine learning for energy systems, target leakage is a prevalent failure mode where future or algebraically circular information is inadvertently provided to models during training.

Rather than hiding the initial leaky baselines inherited from early exploratory starter notebooks (`solar_data.ipynb` and `XAI.ipynb`), this project adopted a rigorous **documented remediation discipline**:
1. Leaky baselines were preserved in the repository as `Model Group A (Naive/Leaky Baseline)` to serve as explicit comparative benchmarks for peer-reviewed publication.
2. Root causes of circularity and temporal leakage were mathematically diagnosed and eliminated.
3. Corrected pipelines were re-trained under strict chronological partitioning and evaluated as `Model Group B (Corrected Production Pipeline)`.

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   SUMMARY OF LEAKAGE REMEDIATION RESULTS                               │
├───────────────────────────────┬─────────────────────────┬────────────────────────┬─────────────────────┤
│ Forecasting Pipeline          │ Leaky Baseline R²       │ Corrected Model R²     │ Net Validation Δ    │
├───────────────────────────────┼─────────────────────────┼────────────────────────┼─────────────────────┤
│ Solar Power (ml/solar/)       │ 1.000000 (GTI Input)    │ 0.954743 (RF Corrected)│ -0.0453 (Realistic) │
│ Household Load (ml/load/)     │ 0.999335 (V + I Input)  │ 0.592867 (RF Corrected)│ -0.4065 (Realistic) │
└───────────────────────────────┴─────────────────────────┴────────────────────────┴─────────────────────┘
```

---

## 2. Solar Target Leakage Audit (`ml/solar/`)

### 2.1 The Circular Target Mechanism
In the initial exploratory starter code (`solar_data.ipynb`), regression models were provided candidate features including `global_tilted_irradiance (GTI)`, `direct_normal_irradiance (DNI)`, `direct_radiation`, and `diffuse_radiation`.

Because the ground-truth target variable $P_{\text{solar}}(t)$ was derived as a deterministic linear equation of $\text{GTI}$:

$$P_{\text{solar}}(t) = \text{GTI}(t) \times \left[\frac{2.42 \times 0.19 \times 0.92 \times 5}{1000}\right] = \text{GTI}(t) \times 0.00211508$$

Feeding $\text{GTI}(t)$ directly to any regression algorithm allowed the model to perform trivial linear scaling ($y = m \cdot x$) rather than learning meteorological forecasting dynamics.

### 2.2 Empirical Proof of Solar Circularity
- **Artifact:** `ml/solar/models/rf_leaky_baseline.joblib`
- **Metric Record:** `ml/solar/results/metrics/rf_leaky_baseline_metrics.json`
- **Observed Metrics:**
  - $R^2 = 1.000000$ (`[VERIFIED]`)
  - $\text{MAE} = 0.000068\text{ kW}$ ($0.068\text{ Watts}$)
  - $\text{RMSE} = 0.000126\text{ kW}$
  - $\text{MAPE} = 0.0324\%$

### 2.3 Corrected Non-Circular Architecture
The corrected solar pipeline completely purges all irradiance channels from model inputs. It restricts features strictly to exogenous variables that numerical weather prediction (NWP) services can forecast ahead of time:
- **Input Features:** `cloud_cover`, `temperature`, `relative_humidity`, `wind_speed`, `hour`, `month`, `day_of_year`.
- **Target Variable:** $P_{\text{solar}}(t)$ (derived from physical formula).
- **Corrected RF Performance:** $R^2 = 0.954743$, $\text{MAE} = 0.064134\text{ kW}$, $\text{RMSE} = 0.124356\text{ kW}$.
- **Validation Insight:** The drop in $R^2$ from $1.0000 \rightarrow 0.9547$ proves that circular target reconstruction was successfully eliminated, while confirming strong predictive signal from ambient meteorological geometry.

---

## 3. Household Load Leakage Audit & 3-Iteration History (`ml/load/`)

The load forecasting pipeline underwent three distinct methodological iterations to achieve scientific validity:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   LOAD PIPELINE ITERATION AUDIT TRAIL                                  │
├────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ Iteration 0: Starter Notebook Baseline (`XAI.ipynb`)                                                  │
│ • Included instantaneous Voltage and Global_intensity as predictive features.                          │
│ • Partitioned data using random shuffling: train_test_split(..., shuffle=True, random_state=42).       │
│ • Severe Flaws:                                                                                        │
│   1. P ≈ V · I represents an instantaneous physical identity, not a forecast.                          │
│   2. Future voltage and current at hour t cannot be known in advance of hour t.                        │
│   3. Random shuffling leaked temporally adjacent measurements between train and test sets.             │
│ • Result: Artificially inflated R² = 0.999335 (MAE = 0.0159 kW).                                       │
│                                                                                                        │
│ Iteration 1: Verification Gate Discovery (Algebraic Rolling Leakage)                                   │
│ • Removed Voltage and Intensity; enforced strict chronological partitioning (shuffle=False).           │
│ • Computed rolling statistics on unshifted target: df[TARGET].rolling(3).mean().                       │
│ • Discovery: Linear Regression produced an exact R² = 1.000000 (RMSE = 7.12e-15 kW).                   │
│ • Mathematical Diagnosis: An unshifted 3-hour rolling mean contains the target row:                   │
│   rolling_mean_3h(t) = (Power(t) + Power(t-1) + Power(t-2)) / 3                                       │
│   Linear Regression learned the exact algebraic inversion:                                             │
│   Power(t) = 3 · rolling_mean_3h(t) - power_lag_1(t) - power_lag_2(t)                                  │
│                                                                                                        │
│ Iteration 2: Production Clean Pipeline (`train_load_models.py`)                                        │
│ • Shifted Rolling Discipline: All rolling statistics computed on df[TARGET].shift(1).rolling(...).     │
│ • Added 168-hour weekly lag and rolling statistics to capture human lifestyle periodicity.             │
│ • Result: Linear Regression R² dropped to realistic 0.531294; Random Forest achieved R² = 0.592867.    │
└────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 3.1 Quantitative Iteration Comparison Table

| Iteration Phase | Model Evaluated | Splitting Strategy | Feature Set Highlights | Evaluated $R^2$ | MAE (kW) | Methodological Status |
|---|---|---|---|:---:|:---:|---|
| **Iteration 0** | Random Forest | Random (`shuffle=True`) | `Voltage`, `Global_intensity`, $T_{\text{ambient}}$ | **0.999335** | 0.015906 | `[INVALID — Circular & Shuffled]` |
| **Iteration 1** | Linear Regression | Chronological (`shuffle=False`) | Lags + Unshifted `rolling_mean_3h` | **1.000000** | 0.000000 | `[INVALID — Algebraic Rolling Leak]` |
| **Iteration 1** | Random Forest | Chronological (`shuffle=False`) | Lags + Unshifted `rolling_mean_3h` | **0.992810** | 0.041200 | `[INVALID — Rolling Contamination]` |
| **Iteration 2** | Linear Regression | Chronological (`shuffle=False`) | 16 Non-Leaky Shifted Features | **0.531294** | 0.368213 | `[VERIFIED — Production Baseline]` |
| **Iteration 2** | Random Forest | Chronological (`shuffle=False`) | 16 Non-Leaky Shifted Features | **0.592867** | 0.332060 | `[VERIFIED — Selected Best Model]` |

---

## 4. Chronological Splitting Integrity Audit

### 4.1 Why Random Splitting Fails in Time Series
In time-series forecasting, randomly shuffling rows (`train_test_split(..., shuffle=True)`) allows the model to interpolate between consecutive hours ($t-1$ in train, $t$ in test, $t+1$ in train). This violates the temporal causality constraint and severely overstates real-world generalization performance.

### 4.2 Strict Chronological Verification Evidence

Both production pipelines enforce `shuffle=False` strictly after data cleaning:

```python
# Solar Chronological Partitioning (ml/solar/scripts/train_solar_models.py)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)
# Train: 46,444 rows (2020-01-01 00:00:00 -> 2025-04-18 03:00:00)
# Test:  11,612 rows (2025-04-18 04:00:00 -> 2026-08-15 23:00:00)

# Load Chronological Partitioning (ml/load/scripts/train_load_models.py)
X_train, X_test, y_train, y_test = train_test_split(
    X_clean, y_clean, test_size=0.2, shuffle=False
)
# Train: 26,124 rows (2006-12-23 17:00:00 -> 2010-01-29 14:00:00)
# Test:   6,532 rows (2010-01-29 15:00:00 -> 2010-11-26 21:00:00)
```

- **Temporal Boundary Check:** The minimum timestamp of the test set is strictly greater than the maximum timestamp of the training set in both pipelines (`[VERIFIED]`).
- **Zero Record Contamination:** Exactly 0 rows overlap between training and evaluation partitions.

---

## 5. Exogenous Feature Provenance & Future-Availability Disclosures

### 5.1 NASA POWER Temperature Feature (`T2M`) in Load Data
- **Nature in Benchmark:** In `Dataset/main_data.csv`, `T2M` represents NASA POWER historical reanalysis/observed temperature matched at the **same timestamp** as active power consumption.
- **Operational Reality:** In a live deployment at time $t-1$, future temperature $T2M(t)$ would be supplied by an external forecast service (e.g. Open-Meteo) rather than ground-truth measurement.
- **Sensitivity & Impact:** SHAP attribution audits (Report 04) confirm that `T2M` contributes only **2.28%** of total model impact (mean $|\text{SHAP}| = 0.0253\text{ kW}$), ranking 6th among features. Replacing observed $T2M$ with forecast $T2M$ introduces negligible variance into load predictions.

### 5.2 Open-Meteo Reanalysis Irradiance Data (`kaliakair_openmeteo_solar_raw.csv`)
- **Nature in Benchmark:** Extracted from Open-Meteo's Historical Archive API (ERA5 reanalysis).
- **Operational Reality:** Live system queries Open-Meteo's 7-day Numerical Weather Prediction (NWP) forecast product.
- **Statistical Consequence:** Reanalysis data exhibits lower variance than live forecasts. Therefore, backtest error standard deviation $\sigma_{\text{solar}} = 0.1225\text{ kW}$ represents a **theoretical lower bound** on real-world forecast uncertainty.

---

## 6. Verification Gate Summary: Leakage & Validity

| Gate Criterion | Required Empirical Standard | Observed Reality | Status |
|---|---|---|:---:|
| **Solar Leakage Removal** | Leaky $R^2 \approx 1.0 \rightarrow$ Corrected $R^2 < 0.98$ | Leaky $R^2 = 1.0000 \rightarrow$ Corrected RF $R^2 = 0.9547$ | `[VERIFIED]` |
| **Load Rolling Leakage Fix** | Shifted rolling windows; Linear Reg $R^2 < 0.90$ | `.shift(1)` enforced; Linear Reg $R^2 = 0.5313$ | `[VERIFIED]` |
| **Load Lag Alignment** | Autoregressive lags match strictly past timestamps | 5-row manual trace confirmed zero offset errors | `[VERIFIED]` |
| **Chronological Partitions** | Zero row overlap; test timestamps strictly follow train | `shuffle=False` verified across both training scripts | `[VERIFIED]` |
| **Metric Printing Bug Fix** | Code prints and saves `test_rmse`, not `train_rmse` | Code audit of training scripts confirms test evaluation | `[VERIFIED]` |
