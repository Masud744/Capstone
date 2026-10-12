# PROJECT MASTER CONTEXT

## Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework

> **How to use this file:** This is a complete project-context document, written so that any AI assistant (or collaborator) reading it can understand the full project — motivation, architecture, data, models, formulas, decision logic, XAI, evaluation plan, and known issues — without needing any other prior conversation. It merges two earlier project drafts (a lightweight "HEMS" version and a heavier "Risk-Aware Framework" research version) into one coherent plan, and incorporates a critical review of the two existing starter notebooks (`solar_data.ipynb`, `XAI.ipynb`), plus a second round of review covering dataset provenance, uncertainty modeling, and forecast-evaluation honesty.

---

## 1. Project Identity

**Official Title:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework

**Previous Working / Proposal Title:** A Risk-Aware and Explainable AI Framework for Residential Energy Management Under Forecast Uncertainty *(also referenced as "A Risk-Aware and Explainable AI Framework for Solar-Aware Residential Energy Management" in early drafts)*

**Short name / System Identity:** Solar-Aware HEMS

**Type:** Undergraduate research-oriented project combining IoT, Machine Learning, Uncertainty Quantification, Explainable AI (XAI), and Human-in-the-Loop decision support.

**One-line pitch:** A system that forecasts solar generation and household load, honestly quantifies how wrong those forecasts might be, and only then decides — transparently and explainably — whether a requested appliance can run on solar without silently pulling from the grid.

---

## 2. Research Question

> Can uncertainty-aware forecasting and explainable AI produce safer, more trustworthy residential energy-management decisions than a system that blindly trusts point predictions of solar and load?

This is **not** an IoT monitoring dashboard project. The research contribution is the chain:

```
Prediction → Uncertainty → Risk-Aware Decision → Explanation → (Human Confirmation) → Action
```

---

## 3. Why Two Earlier Drafts Existed (context, not to be repeated elsewhere)

| | Draft A — "HEMS" | Draft B — "Risk-Aware Framework" (original idea) |
|---|---|---|
| Focus | Concrete per-device ALLOW/DENY + future scheduling | Formal uncertainty math + human-in-the-loop + full IoT stack |
| Weakness | Safety-margin method left vague; no load uncertainty; no human confirmation step | Heavier scope (ESP32+MQTT+InfluxDB+MongoDB) than a single-semester prototype easily supports |
| Strength | Simple, demoable, clear user-facing feature ("can I run the washing machine now / when should I run it?") | Statistically defensible safety margin (`k×σ` + empirical coverage), human trust, structured experiments |

**Decision:** This document merges them — Draft B's uncertainty/risk methodology and human-in-the-loop control are adopted as the scientific backbone; Draft A's device-level ALLOW/DENY framing and scheduling feature are adopted as the concrete, demoable output.

---

## 4. Starting Notebooks — What They Actually Contain, and Critical Issues Found

Two notebooks already exist and their models/pipelines **must be reused** (per project requirement), but several methodological issues were found and must be fixed before results are valid. Most are examples of **target leakage** (a feature near-deterministically related to the label); one is a **dataset provenance / external validity** issue that must be disclosed rather than "fixed."

### 4.1 `solar_data.ipynb` — Solar Power Estimation

- **Data:** `kaliakair_openmeteo_solar_raw.csv` (Open-Meteo data for Kaliakair, Bangladesh). Hourly records with `temperature_2m, shortwave_radiation, direct_radiation, diffuse_radiation, direct_normal_irradiance, global_tilted_irradiance (GTI), relative_humidity_2m, cloud_cover, wind_speed_10m`.
- **Target construction (physical formula, not measured):**

  ```
  solar_power_kW = GTI × PANEL_AREA × PANEL_EFFICIENCY × SYSTEM_PERFORMANCE × NUMBER_OF_PANELS / 1000
  ```

  Current constants in the notebook: `PANEL_AREA = 2.42 m²`, `PANEL_EFFICIENCY = 0.19`, `SYSTEM_PERFORMANCE = 0.92`, `NUMBER_OF_PANELS = 10`.
  ⚠️ **Inconsistency — must resolve before finalizing:** a code comment says "৫টি প্যানেলের জন্য" (for 5 panels) but `NUMBER_OF_PANELS = 10`. Confirm the real installed/assumed panel count (check the source spec sheet or installation plan this constant was copied from) and make the code comment and the constant agree. Whichever value is correct, state it explicitly in the paper's system-description section so results are reproducible.

- **Models tried:** RandomForestRegressor, XGBoost, SVR (with `StandardScaler`), DecisionTreeRegressor. Metrics: MAE, R². Split: `train_test_split(..., shuffle=False)` — ✅ correct, chronological.

- **🚩 Critical issue — circular target:** `global_tilted_irradiance` is used both to *derive* the label and as a **model input feature**. Since the label is a near-linear function of GTI, any model trained this way will report a near-perfect R² **without learning anything meaningful about forecasting** — it is just reconstructing an algebra formula.

- **✅ Fix / reframing:** The real forecasting problem is not "GTI → power" (that's just the physical formula, no ML needed). It is: *given only variables that Open-Meteo can actually forecast for a future hour (cloud cover, temperature, humidity, wind speed — i.e., the **forecast product**, not a same-timestamp historical reading), predict solar power.* Two legitimate research paths:
  1. **Direct physical calculation** on top of Open-Meteo's *forecast* GTI (if the forecast API exposes GTI) — no ML required, but forecast GTI itself carries error, which becomes the object of uncertainty modeling (see §6).
  2. **ML-based correction/estimation** using non-circular forecast features (cloud cover, temperature, humidity, wind — **not** GTI/DNI/DHI if those were used to derive the target) to see whether ML adds value over the plain formula. Keep RF/XGBoost/SVR/DT here — this is the "existing models must be reused" requirement satisfied, but on the corrected feature set.
  3. Report both approaches side-by-side as an experiment: *"Does ML forecasting beat the deterministic physical formula applied to forecast irradiance?"* — this is a genuine, defensible research comparison instead of an accidentally-inflated R².

- **🚩 New issue — forecast vs. reanalysis mismatch (must be checked and disclosed):** Open-Meteo (and most weather providers) serve two different kinds of GTI/irradiance data: a **forecast product** (issued ahead of time, genuinely uncertain) and a **historical/reanalysis product** (computed after the fact from satellite/ground truth, near-perfect hindsight). If the backtest for σ_solar (§6) was built using *reanalysis* GTI instead of the *forecast* GTI the live system will actually receive at deployment time, the measured σ_solar will be **artificially small** — the real system will be less accurate than the paper reports. Action items:
  1. Confirm which Open-Meteo endpoint/product `kaliakair_openmeteo_solar_raw.csv` came from.
  2. If it is reanalysis/historical data, either (a) pull the actual archived forecast product for the same period if Open-Meteo offers one, or (b) explicitly state in the Limitations section that σ_solar was estimated on historical (not live-forecast) irradiance and therefore represents a **lower bound** on real-world forecast uncertainty, not the true deployment-time error.

### 4.2 `XAI.ipynb` — Household Load Model + SHAP

- **Data:** `main_data.csv` — columns (`Global_active_power, Voltage, Global_intensity, MO, HR, T2M`) match the **UCI Household Electric Power Consumption** dataset (`Global_active_power`, `Voltage`, `Global_intensity`) merged with **NASA POWER** (`T2M` = temperature at 2m).
- **Features used:** `Voltage, intensity, Month, Hour, Temperature` → **Target:** `Power`.
- **Model:** RandomForestRegressor (`n_estimators=100, max_depth=10`). **XAI:** `shap.TreeExplainer`, global summary plot, dot plot, force plot, waterfall plot, and a custom top-feature function.

- **🚩 Critical issue #1 — circular target (more severe than the solar case):** Electrical power is (approximately) `Power = Voltage × Current`, and `Global_intensity` is essentially the current draw. Predicting instantaneous `Power` from **simultaneous** `Voltage` and `Global_intensity` is close to solving a known equation, not forecasting. Worse, in a *real deployment*, future voltage/current at time *t* are **not knowable in advance** — they can't be inputs to a "future load" forecast.
- **🚩 Critical issue #2 — random train/test split:** `train_test_split(X, y, test_size=0.2, random_state=42)` shuffles rows. For time-series data this leaks temporally-adjacent information between train and test (unlike the solar notebook, which correctly used `shuffle=False`).
- **🚩 Minor bug:** `test_rmse` is computed but never printed; the printed value is `train_rmse` — worth fixing regardless.

- **✅ Fix:** Drop `Voltage` and `Global_intensity` as features entirely. Rebuild using **only genuinely-future-available information**:
  - Lag features: `Power(t-1), Power(t-2), Power(t-3), Power(t-24), Power(t-48)`
  - Calendar features: `Hour, Day-of-week, Month, is_weekend`
  - `Temperature` (from a weather **forecast**, not a same-timestamp reading, for genuine future prediction)
  - Rolling statistics: `rolling_mean_3h, rolling_mean_24h, rolling_std_24h`

  Keep RandomForest + SHAP (TreeExplainer, summary/dot/force/waterfall plots) — the XAI pipeline itself is technically sound and reusable; only the **feature set** and the **split strategy** (`shuffle=False`, chronological) need to change.

  ⚠️ **Needs verification:** does `main_data.csv` retain a continuous datetime column (not just separate `MO`/`HR` fields)? Lag features require true chronological ordering without gaps. **This must be checked in the raw data before Phase 4 can start.**

### 4.3 Dataset Provenance — Load Data (must be an explicit, disclosed limitation)

- `main_data.csv` is the **UCI Individual Household Electric Power Consumption** dataset: one household in **Sceaux, France**, **2006–2010**. It is **not** Bangladesh data, and it does **not** overlap in time with the solar data (Open-Meteo, ~2020s).
- Searched for a comparable public **individual-household** smart-meter dataset for Bangladesh — none was found. The closest available public BD datasets are **institutional/national-level**, not household-level:
  - **UniEload** (2026) — hourly voltage/current/power-factor + weather at a public university substation (Gopalganj Science & Technology University), Aug 2023–Sep 2025.
  - **BUET campus load dataset** (arXiv 2508.14069) — daily load demand of a university dormitory/campus, 2015/2016/2021/2022.
  - PGCB/BPDB national or divisional-level generation/demand/load-shedding datasets (Mendeley, various years) — grid-level, not household-level.
- **Required disclosure (Limitations section, verbatim idea to adapt):**
  > "The load-forecasting methodology is developed and validated on the UCI benchmark dataset (Sceaux, France, 2006–2010) due to the absence of a comparable public household-level smart-meter dataset for Bangladesh. Results should be read as **methodology validation**, not as region-specific consumption claims. The risk-aware decision framework itself is dataset-agnostic and generalizes to any household load/solar pair. Load and solar data are not temporally co-located; their integration (§6) is a **simulated/synthetic pairing** via hour-of-day and month alignment, not a real matched time series — this is disclosed rather than presented as a genuine joint measurement."
- **Status: hardware already available — this is now a required part of the plan, not optional.** ESP32 + voltage sensor + ACS712 (current sensor) + temperature sensor are on hand. Since this is a **capstone project with a mandatory paper/journal submission**, the real-BD case study is upgraded from "nice-to-have" to a **core deliverable**:
  1. Collect at least **2–4 weeks** (more if the timeline allows — longer duration = stronger paper) of real household `Voltage, Current (→ compute Power = V×I×pf, or log directly), Temperature` data at a reasonable sampling rate (e.g., every 1–5 minutes is enough; no need for UCI's 1-minute granularity unless easy to sustain).
  2. Run the **exact same pipeline** (feature engineering, RandomForest + lag/calendar features, SHAP, risk module, decision engine) on this local data as a second, independent validation — not a replacement for the UCI-trained model, but a parallel case study.
  3. This directly answers the single most likely reviewer question ("does this generalize beyond the France dataset?") with real evidence instead of only a disclosed limitation — meaningfully strengthens the journal submission.
  4. **Safety reminder:** ACS712 and voltage sensing on live mains wiring must go through properly rated, isolated, enclosed circuitry — never prototype current/voltage sensing directly on exposed mains without proper isolation (opto-isolators, rated enclosures, a qualified person's help if unsure). This applies whether it's just for logging or also for relay-based appliance control.

---

## 5. System Architecture

```
                    Solar/Weather Forecast API (Open-Meteo)
                                 │
                                 ▼
                     ┌─────────────────────┐
                     │  Solar Forecasting   │──► Predicted Solar(t)
                     │  Model (RF/XGB/SVR/DT)│
                     └─────────────────────┘
                                 │
                                 ▼
                     ┌─────────────────────┐
                     │   Risk Module        │──► Safe Solar(t)
                     │  (σ_solar, k, coverage)│
                     └─────────────────────┘
                                 │
Historical Load Data ──► ┌─────────────────────┐
                          │ Load Forecasting     │──► Predicted Load(t)
                          │ Model (RF + lag feats)│
                          └─────────────────────┘
                                 │
                                 ▼
                     ┌─────────────────────┐
                     │   Risk Module        │──► Conservative Load(t)
                     │  (σ_load)             │
                     └─────────────────────┘
                                 │
                                 ▼
                     ┌─────────────────────┐
                     │  DECISION ENGINE      │──► Safe Surplus(t)
                     │  (rule-based)          │──► ALLOW / DENY
                     └─────────────────────┘
                                 │
                    ┌────────────┼────────────┐
                    ▼            ▼            ▼
                 SHAP        Rule-based    Scheduling
             (prediction    (decision       (best future
              explanation)  explanation)    start time)
                    │            │            │
                    └────────────┼────────────┘
                                 ▼
                          React/Streamlit Dashboard
                                 │
                     ┌───────────┼───────────┐
                     ▼           ▼           ▼
                  ACCEPT      REJECT      MANUAL
                     │
                     ▼
               FastAPI → ESP32 (HTTP Poll / Ingest) → Relay → Appliance
                      │
                      ▼
                Logged (SQLite/CSV initially; MongoDB/InfluxDB optional later)
```

---

## 6. Uncertainty & Safety Margin (Risk Module) — the scientific core

### 6.1 Forecast error

For both solar and load, after backtesting the model on a held-out chronological test set:

```
error(t) = actual(t) − predicted(t)
```

### 6.2 Uncertainty measure — conditional, not a single global number

A single global `σ = standard_deviation(errors)` treats a clear, easily-predictable noon hour the same as a rapidly-clouding afternoon hour, which is unrealistic (forecast error is **heteroskedastic** — its variance changes with conditions). Two upgrades, in increasing order of effort:

1. **Minimum viable version (baseline):** compute one global `σ_solar` and one global `σ_load`, exactly as originally planned — acceptable as a first working baseline, but must be labeled as such.
2. **Recommended upgrade:** bucket errors by a relevant condition and compute `σ` per bucket:
   - Solar: bucket by cloud-cover range (e.g., clear / partly cloudy / overcast) or by forecast horizon.
   - Load: bucket by hour-of-day or weekday/weekend.

   ```
   σ_solar(cloud_bucket)   e.g. σ_clear = 0.15 kW, σ_overcast = 0.55 kW
   ```
3. **Stretch goal (strongest, most publishable):** quantile regression or conformal prediction to get a genuine prediction interval per instance instead of a fixed `k×σ` band. Only pursue this if Phase 4–6 timeline allows; the bucketed version already fixes the main scientific weakness of a flat global `σ`.

Report whichever version was actually used, plainly, so results are not overstated.

### 6.3 Safety margin

```
Safety Margin = k × σ
```

`k` is a risk/conservativeness parameter — **not arbitrarily chosen**. It is selected via the empirical coverage experiment below. If §6.2's bucketed σ is used, the safety margin naturally varies by condition even for a fixed `k`.

### 6.4 Effective / Safe Solar

```
Safe Solar(t) = max(0, Predicted Solar(t) − k × σ_solar(t))
```

(`σ_solar(t)` is either the global value or the bucket/condition-specific value from §6.2, depending on which version is implemented.)

### 6.5 Conservative Load

```
Conservative Load(t) = Predicted Load(t) + k × σ_load(t)
```

(Load is pushed *up*, not down — we want to be conservative about how much power the house will actually consume.)

### 6.6 Safe Surplus

```
Safe Surplus(t) = Safe Solar(t) − Conservative Load(t)
```

### 6.7 Choosing k — Empirical Coverage (not a guessed % confidence)

For each candidate `k` (e.g., 1.0, 1.5, 2.0), on the test set compute:

```
Coverage Rate(k) = ( count of t where Actual Solar(t) ≥ Safe Solar(t) ) / (total t) × 100%
```

Do **not** assume `k=1.5 → 86% confidence` from a textbook normal-distribution table — measure it directly against real residuals, because forecast errors are rarely perfectly normal. Report a **coverage vs. utilization trade-off table**, e.g.:

| k | Coverage | Avg. Safe Surplus (utilization) | Interpretation |
|---|---|---|---|
| 1.0 | ~72% | High | Aggressive — more ALLOWs, more risk |
| 1.5 | ~89% | Medium | Balanced |
| 2.0 | ~96% | Low | Conservative — many missed ALLOWs |

Pick the `k` that balances safety against not being needlessly over-conservative (§6.8).

⚠️ **New — per-horizon coverage (important if multi-step scheduling, §8.2, is implemented):** if the load model forecasts several hours ahead recursively, errors accumulate step-by-step, so uncertainty at hour+1 is smaller than at hour+4. A single coverage table across all horizons pooled together can hide this. Recommended: report the coverage table **separately for each forecast horizon** (t+1, t+2, t+3, t+4), and/or let `k` (or `σ`) scale with horizon rather than staying fixed. At minimum, disclose in the paper that a fixed `k` across horizons is a simplification.

### 6.8 Risk vs. Utility Trade-off — metrics to track

**Risk side:** over-commitment rate, shortfall rate, unexpected grid-usage events.
**Utility side:** solar utilization %, grid dependency %, average appliance delay, energy savings.

---

## 7. Device Input Format

```json
{
  "device_name": "Washing Machine",
  "rated_power_kW": 1.2,
  "duration_hours": 1,
  "priority": "LOW",
  "preferred_time_window": ["09:00", "18:00"]
}
```

```
Device Energy (kWh) = Device Power (kW) × Duration (h)
```

Appliance priority tiers (kept from the Risk-Aware draft):

| Priority | Examples | Behavior |
|---|---|---|
| HIGH | refrigerator, essential lighting | never delayed |
| MEDIUM | AC | can be deferred |
| LOW | washing machine, water heater | freely scheduled |

---

## 8. Decision Engine (rule-based, not a trained classifier)

**Why rule-based, not a trained ALLOW/DENY classifier:** there is no historical labeled ALLOW/DENY outcome dataset, the rule is fully transparent, and it is trivially explainable — training a classifier here would add opacity with no real benefit. (This matches both original drafts.)

### 8.1 Instantaneous check

```
IF Safe Surplus(t) ≥ Device Power:
    → ALLOW
ELSE:
    → DENY
```

### 8.2 Duration-aware check (important refinement)

A single snapshot at the *start* time is not enough for a device that runs for a full hour — solar can drop mid-run. The safer approach:

```
FOR each sub-interval within the requested duration:
    compute Safe Surplus(t_i)
IF min(Safe Surplus over all t_i) ≥ Device Power:
    → ALLOW
ELSE:
    → DENY
```

⚠️ **Engineering note:** if the load model uses lag features (`Power(t-1)`, etc.), forecasting several steps ahead requires either **recursive forecasting** (feed each step's own prediction back in as the next step's lag) or a **direct multi-step model** relying more on calendar/forecast-weather features and less on short lags. This must be tested empirically in Phase 5/6 — don't assume one approach works without checking. See also §6.7 on per-horizon uncertainty growth.

### 8.3 Worked numeric example

**Scenario:** 11:00 AM, user requests Washing Machine (1.2 kW, 1 hour).

```
Predicted Solar(11AM)      = 2.10 kW      (from Open-Meteo forecast features)
σ_solar (from backtest)    = 0.35 kW
k (chosen via coverage)    = 1.5
Safety Margin               = 1.5 × 0.35 = 0.525 kW
Safe Solar                  = 2.10 − 0.525 = 1.575 kW

Predicted Load(11AM)        = 0.65 kW     (lag+calendar features)
σ_load (from backtest)      = 0.15 kW
Conservative Load            = 0.65 + 0.15 = 0.80 kW

Safe Surplus                 = 1.575 − 0.80 = 0.775 kW

Device Power                 = 1.2 kW
0.775 kW < 1.2 kW  →  DECISION: ❌ DENY
```

---

## 9. Future Device Scheduling

Run the §8.3 calculation for each future hour in the user's allowed window:

| Time | Safe Surplus | Decision |
|---|---|---|
| 11 AM | 0.775 kW | ❌ DENY |
| 12 PM | 1.35 kW | ✅ ALLOW |
| 1 PM | 1.42 kW | ✅ ALLOW |
| 2 PM | 1.10 kW | ❌ DENY (cloud cover rising) |

```
Recommended Start Time: 12:00 PM
```

---

## 10. Explainable AI — Two Distinct Layers (do not merge them)

### 10.1 SHAP — explains the *prediction*

```
Load prediction contributors:
  Temperature      → +0.08 kW
  lag_24h          → +0.05 kW
  Hour             → +0.03 kW

Solar prediction contributors:
  Cloud cover forecast (65%) → decreased predicted solar
```

Values must come from the actual `TreeExplainer` output on the actual trained model — never invented.

### 10.2 Rule-based reasoning — explains the *decision*

```
Status: DENIED

Expected Safe Solar: 1.575 kW
Expected Conservative Load: 0.80 kW
Safe Surplus: 0.775 kW
Device Requirement: 1.2 kW

Reason: Safe surplus is lower than the device's required power.
Recommended time: 12:00 PM (Safe Surplus 1.35 kW)
```

---

## 11. Human-in-the-Loop Control (kept from the Risk-Aware draft — important novelty)

The system is **not** fully autonomous.

```
AI Recommendation → Explanation → User: ACCEPT / REJECT / MANUAL
```

- **ACCEPT** → FastAPI → ESP32 (HTTP Poll) → Relay → Appliance
- **REJECT** → logged only
- **MANUAL** → user directly controls; AI recommendation bypassed

All decisions/actions are logged (SQLite/CSV in the prototype phase; MongoDB/InfluxDB only if the hardware layer is built).

---

## 12. Software Architecture

### Backend — FastAPI

| Endpoint | Method | Purpose |
|---|---|---|
| `/predict/solar` | GET | Solar forecast for a future time |
| `/predict/load` | GET | Load forecast for a future time |
| `/risk/margin` | GET | Current σ, k, safety margin |
| `/device/check` | POST | ALLOW/DENY for a device request |
| `/schedule/recommend` | POST | Best future start time |
| `/xai/explanation` | GET | SHAP + rule-based explanation |
| `/action` | POST | Accept/Reject/Manual logging |
| `/ingest` | POST | (optional) ESP32 sensor data |

### Frontend

- **Phase 1:** Streamlit + Plotly (fast to build, good for a research prototype)
- **Phase 2 (optional/stretch):** React + Recharts for a production-style dashboard

### Data storage

- **Phase 1 (recommended default):** SQLite or flat CSV — sufficient for a single-home prototype and avoids unnecessary infra overhead.
- **Optional/stretch, only if live ESP32 hardware is actually built:** InfluxDB (time-series sensor data) + MongoDB (decisions/logs).

### Hardware — now a core project component (already available)

**On hand:** ESP32, voltage sensor module, ACS712 current sensor, temperature sensor (+ relay module for the human-in-the-loop ACCEPT action, per §11).

**Role in the project:**
1. **Capstone demo layer** — live sensor readings feeding the dashboard, real ALLOW/DENY decisions, real ACCEPT→relay control. This is the tangible, demoable artifact for capstone evaluation.
2. **Research/paper layer** — the same hardware produces the 2–4+ week real-BD-household dataset described in §4.3, used as an independent case-study validation of the risk-aware framework alongside the UCI-based validation. This is what elevates the paper from "validated only on a foreign benchmark" to "validated on benchmark + demonstrated on real local hardware and data."

**Safety note (kept from both drafts):** do not experiment with mains voltage on a breadboard; use properly rated, enclosed, certified switching hardware and isolation for any current/voltage sensing or relay-based appliance control.

---

## 13. ML / Tech Stack

| Layer | Technology |
|---|---|
| Solar models | RandomForest, XGBoost, SVR, DecisionTree (scikit-learn/xgboost) |
| Load model | RandomForest (scikit-learn) |
| XAI | SHAP (`TreeExplainer`) |
| Backend | FastAPI |
| Dashboard | Streamlit + Plotly (Phase 1), React (Phase 2 optional) |
| Weather/Solar API | Open-Meteo (forecast — verify product type, see §4.1), NASA POWER (historical validation) |
| Load dataset | UCI Household Electric Power Consumption (France, 2006–2010 — see §4.3 for disclosed limitation) |
| Storage | SQLite/CSV (Phase 1) → InfluxDB + MongoDB (optional stretch) |
| Hardware (optional) | ESP32, PZEM-004T, relay module, HTTP REST API |

---

## 14. Evaluation Plan — Three Levels

### Level 1 — Solar Model
MAE, RMSE, R², (MAPE where meaningful) — reported **separately** for "physical formula only" vs "ML on non-circular features" (see §4.1 fix), and separately noting whether backtest used forecast or reanalysis irradiance (see §4.1 new issue).

### Level 2 — Load Model
MAE, RMSE, R², evaluated with **time-based** (chronological) validation only — never a random split.

### Level 3 — Decision Engine (the part plain ML metrics miss)
- Incorrect ALLOW rate (device allowed but actually needed grid power)
- Incorrect DENY rate (overly conservative, missed a viable window)
- Coverage rate at chosen `k` (overall, and per-horizon if multi-step scheduling is implemented — see §6.7)
- Grid dependency %, solar utilization %
- Scheduling success rate
- Safety-violation count

> **Key principle:** safety is prioritized over aggressive solar utilization — an incorrect ALLOW (false confidence → unexpected grid draw) is worse than an incorrect DENY (missed opportunity).

### Level 4 — Dataset & External Validity (new)
- Explicit Limitations section per §4.3: dataset provenance, geography/time mismatch, synthetic pairing of solar and load, and (if built) the real-BD case study as supporting evidence.

---

## 15. Research Experiments

1. **Risk-Aware vs Naive** — raw predicted solar vs. Safe Solar: does the risk module reduce over-commitment?
2. **k-Sensitivity** — compare k = 1.0 / 1.5 / 2.0 on coverage, shortfall, grid dependency, utilization.
3. **Global vs. Conditional σ** — compare the flat global-σ baseline (§6.2 option 1) against the bucketed/conditional σ (§6.2 option 2) on coverage and utilization, to demonstrate the value of the uncertainty upgrade.
4. **XAI & User Acceptance** — recommendation-only vs. recommendation+explanation; measure Accept-rate.
5. **Energy Saving** — with vs. without the system; control for weather.

---

## 16. Capstone vs. Journal — Dual Deliverable Strategy

This project has **two simultaneous goals** with different (but overlapping) requirements: a **capstone deliverable** (working system, demoable, evaluated by supervisors/examiners) and a **journal paper** (methodological rigor, defensible claims, peer-reviewed).

| | Capstone focus | Journal focus |
|---|---|---|
| Priority | Working end-to-end system: firmware → backend → dashboard → decision → action | Defensible methodology, honest evaluation, reproducibility |
| Dataset | Real ESP32 sensor data is the star — "it actually works on my setup" | UCI (or other benchmark) validation is the credibility anchor; real data is the differentiator |
| Hardware role | Core, visible, demoable | Supporting evidence (case study), not the sole basis of claims |
| Writing | System description, architecture diagrams, screenshots, live demo | Related work, formal evaluation tables (§14), ablations (§15), explicit Limitations (§4.3) |

**Practical sequencing suggestion:**
1. Build/fix the two notebooks' pipelines on UCI + Open-Meteo first (Phases already implied in §4) — this is the fast path to a working, defensible baseline for both capstone and paper.
2. In parallel or immediately after, start the ESP32 data-logging (§4.3, §12) — the earlier this starts, the more weeks of real data accumulate, and duration directly strengthens the paper's case-study section.
3. Build the FastAPI + dashboard + decision engine against whichever dataset is ready first (likely UCI), then re-run/validate against the growing ESP32 dataset as it accumulates — don't block system-building on waiting for enough real-world data.
4. For the paper: report UCI-based results as the primary quantitative evaluation (larger, cleaner, more data → more statistically meaningful MAE/RMSE/coverage numbers), and the ESP32 case study as a real-world demonstration/validation section — this framing is honest and plays to each dataset's actual strength (UCI = scale and rigor, ESP32 = local real-world relevance).

---

## 17. Known Open Items / To-Verify Checklist

- [ ] Resolve panel-count inconsistency (5 vs 10) in `solar_data.ipynb` (§4.1)
- [ ] Confirm whether Open-Meteo GTI used for solar backtest is forecast or reanalysis product (§4.1)
- [ ] Confirm `main_data.csv` retains a continuous datetime column for lag-feature construction (§4.2)
- [ ] Decide global vs. bucketed σ for v1 (§6.2) — document whichever is used
- [ ] Draft explicit Limitations section covering dataset provenance (§4.3)
- [ ] Decide whether ESP32/PZEM real-data case study is in scope for this semester (§4.3, §12)
- [ ] If multi-step scheduling is implemented, decide recursive vs. direct multi-step load forecasting and report per-horizon coverage (§6.7, §8.2)
- [ ] Start ESP32 (voltage sensor + ACS712 + temperature sensor) data logging as early as possible — duration directly strengthens the journal case-study section (§4.3, §12, §16)
- [ ] Confirm target journal/venue type — a BD/developing-country-energy-focused venue will weight the real-hardware case study more heavily than a general ML-methods venue (§16)
