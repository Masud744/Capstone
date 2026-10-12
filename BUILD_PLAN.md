# BUILD PLAN — End-to-End Execution Spec
## Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework

> **Purpose of this file:** This is a strict execution spec for whoever (human or AI agent) builds this project. Read this alongside `PROJECT_MASTER_CONTEXT.md` (methodology/research reasoning) — that file explains *why*; this file specifies *what to build, in what order, and what to save where*. Every phase must produce artifacts saved to disk in the folder structure below, not just "run and discard" — the ML phase in particular exists to generate paper-ready evidence (code + trained models + plots + metrics + comparison tables), not just a working demo.

**Inputs the user will provide:** (1) `main_data.csv` (UCI Household load dataset), (2) `kaliakair_openmeteo_solar_raw.csv` (Open-Meteo solar dataset for Kaliakair, BD).

**Hardware already available:** ESP32, 2× 4-channel relay module, ACS712 current sensor, voltage sensor module, DHT22 temperature sensor.

**Non-negotiable rule for every phase:** every model trained, every experiment run, every plot generated gets saved to its designated folder with a filename that says what it is — nothing stays only in a notebook cell output or a chat response. Future-you (writing the paper) should be able to open the `results/` folders and find everything without re-running code.

**Verify-before-proceed discipline (applies to every phase below):** "ran without crashing" is not the same as "done." Each phase has an explicit **Verification Gate** — a set of checks to actually look at, judge, and act on before moving to the next phase. This means:
- If a metric looks suspicious (accuracy too high → likely leakage; accuracy too low → likely a feature/data problem), **stop and investigate why**, don't just record the number and move on.
- If a fix is attempted, re-run and re-check — this may take more than one iteration. Log what was tried and what changed, even the failed attempts (this is genuinely useful for the paper's Discussion section).
- A phase is only "done" when its Verification Gate passes, not when its steps have merely been executed once.

---

## 0. Repository / Folder Structure

Create this structure at the project root before starting Phase 1:

```
project-root/
│
├── ml/
│   ├── solar/
│   │   ├── data/                      # raw + processed solar CSVs
│   │   ├── scripts/                   # training scripts (one per model or one parametrized script)
│   │   ├── models/                    # saved model files (.joblib/.pkl), one per trained model
│   │   ├── results/
│   │   │   ├── metrics/               # MAE, RMSE, R², MAPE per model — .csv AND .json
│   │   │   ├── plots/                 # predicted-vs-actual, residuals, feature importance — .png
│   │   │   └── comparison_table.csv   # all solar models side by side
│   │   └── README.md                  # what was tried, what worked, leakage issue + fix explained
│   │
│   ├── load/
│   │   ├── data/
│   │   ├── scripts/
│   │   ├── models/
│   │   ├── results/
│   │   │   ├── metrics/
│   │   │   ├── plots/
│   │   │   └── comparison_table.csv
│   │   └── README.md
│   │
│   ├── xai/
│   │   ├── shap_outputs/              # summary/dot/force/waterfall plots, per model
│   │   └── README.md
│   │
│   └── risk_module/
│       ├── coverage_experiments/      # k=1.0/1.5/2.0 tables + coverage-vs-utilization plots
│       └── README.md
│
├── backend/
│   ├── app/                           # FastAPI source (main.py, routers/, services/, models/)
│   ├── tests/                         # incl. the §8.3 worked example as a test case
│   └── README.md
│
├── firmware/
│   ├── esp32/                         # Arduino/PlatformIO source
│   ├── wiring_diagrams/               # sensor + relay wiring, as images
│   └── README.md
│
├── frontend/
│   ├── src/                           # dashboard source (Streamlit app.py or React app)
│   └── README.md
│
├── docs/
│   ├── architecture_diagrams/
│   ├── api_docs/                      # endpoint list + example request/response
│   └── PROJECT_MASTER_CONTEXT.md      # already written — methodology reasoning
│
└── paper_assets/
    ├── figures/                       # final, polished, paper-ready figures only
    ├── tables/                        # final, polished tables (markdown/LaTeX)
    └── limitations_and_disclosures.md # pulled from PROJECT_MASTER_CONTEXT §4.3
```

Each `README.md` inside `ml/*/` is written **for the paper** — plain description of what was tried, what the numbers were, what issue was found and how it was fixed. These become the first draft of the paper's Methodology/Results sections.

---

## PHASE 1 — Solar Model Training (`ml/solar/`)

**Goal:** produce a defensible, non-circular solar forecasting pipeline with a full model comparison.

1. Load `kaliakair_openmeteo_solar_raw.csv`. Confirm datetime continuity.
2. **Reproduce the original circular-target issue first, on purpose, as a documented baseline** — train RF on GTI-inclusive features, show the artificially high R². This becomes "Model Group A: naive/leaky baseline" in the comparison table — useful for the paper to show *why* the fix mattered, not something to hide.
3. Build the corrected feature set (cloud cover, temperature, humidity, wind speed — no GTI/DNI/DHI as input since those derived the label).
4. Train on corrected features, chronological split (`shuffle=False`):
   - RandomForestRegressor
   - XGBoost
   - SVR (with StandardScaler)
   - DecisionTreeRegressor
   - (Optional 5th: simple Linear Regression as a naive baseline for the table)
5. Also compute the **pure physical-formula approach** (§4.1 in master context) as its own row in the comparison table — no ML, just the formula applied to forecast GTI.
6. **Before training, generate EDA figures** — reviewers expect to see the data characterized, not just final metrics:
   - Target variable (solar power) distribution histogram → `results/plots/eda_target_distribution.png`
   - Full-period time-series plot of raw solar power → `results/plots/eda_timeseries_full.png`
   - Hourly boxplot (solar power by hour-of-day, shows the daily sun curve) → `results/plots/eda_hourly_boxplot.png`
   - Monthly boxplot (shows seasonal pattern) → `results/plots/eda_monthly_boxplot.png`
   - Correlation heatmap of all candidate input features → `results/plots/eda_correlation_heatmap.png`
7. For **every** model (leaky baseline + 4-5 corrected + physical formula), generate and save this exact figure set — this is the standard figure set used in energy-forecasting papers, so match it exactly, not a subset:
   - the trained model file → `models/`
   - MAE, RMSE, R², MAPE → `results/metrics/` (both `.csv` and `.json`)
   - **Actual-vs-Predicted time-series plot** (test period, both lines overlaid, legend) → `results/plots/{model}_timeseries.png`
   - **Actual-vs-Predicted scatter plot** with a y=x reference line and R² annotated directly on the plot (this specific figure appears in nearly every forecasting paper) → `results/plots/{model}_scatter.png`
   - **Residual-vs-predicted plot** (checks for systematic bias) → `results/plots/{model}_residuals.png`
   - **Residual distribution histogram** (checks error is roughly centered/symmetric) → `results/plots/{model}_residual_hist.png`
   - **Feature importance bar chart** (tree-based models only) → `results/plots/{model}_feature_importance.png`
8. Compile a numeric `results/comparison_table.csv` (rows = models, columns = MAE/RMSE/R²/MAPE) **and** its visual counterpart, a grouped bar chart comparing all models on each metric → `results/plots/model_comparison_bar.png` — this bar chart, not the raw CSV, is what typically gets embedded directly in the paper's Results section.
9. Write `ml/solar/README.md`: describe the leakage found, the fix, and summarize the comparison table in plain language.
10. Explicitly check and note in the README whether the Open-Meteo data used is forecast or reanalysis product (§4.1 disclosure).

Expected model count from this phase alone: **5-6 models** (leaky baseline, RF/XGB/SVR/DT/Linear on corrected features) **+ 1 physical-formula row.**

### Phase 1 Verification Gate — do not proceed to Phase 2 until:

- [ ] The leaky baseline shows a suspiciously high R² (e.g. >0.98) **and** the corrected models show a visibly lower, more realistic R² — if the corrected models are *just as high* as the leaky baseline, leakage likely wasn't actually removed; re-check the feature list.
- [ ] If corrected-model accuracy is poor (e.g. R² noticeably low, or MAE large relative to typical solar power values in the data), **don't just report it** — diagnose first: check for missing/bad values in the forecast features, try adding a few more forecast-available features (e.g. hour-of-day, day-of-year for seasonal signal), try hyperparameter tuning on the best-performing algorithm, and re-run. Document each iteration tried in the README, including ones that didn't help.
- [ ] Open every generated plot and visually confirm it isn't blank, corrupted, or mislabeled (wrong axis units, missing legend) — a script exiting without error does not guarantee the plot is actually correct.
- [ ] The scatter plot's points should roughly hug the y=x line for a good model — if they clearly don't but R² still reads high, something is off (check for a scaling bug) and investigate before trusting the number.
- [ ] `comparison_table.csv` values match what's shown in `model_comparison_bar.png` (a manual cross-check — mismatches here usually mean a stale plot from an earlier run).

---

## PHASE 2 — Load Model Training (`ml/load/`)

**Goal:** same rigor as Phase 1, applied to `main_data.csv`.

1. Confirm `main_data.csv` has a continuous datetime column (check before building lag features — flagged as a hard requirement in master context §4.2).
2. **Reproduce the circular baseline on purpose, documented:** RF trained with `Voltage`+`Global_intensity` as features, random split — show the inflated performance. "Model Group A: naive/leaky baseline."
3. Build the corrected feature set: `Power(t-1), Power(t-2), Power(t-3), Power(t-24), Power(t-48)`, `Hour, Day-of-week, Month, is_weekend`, `Temperature` (T2M), `rolling_mean_3h, rolling_mean_24h, rolling_std_24h`.
4. Train on corrected features, **chronological split** (`shuffle=False`):
   - RandomForestRegressor (main model — keep `n_estimators=100, max_depth=10` as a starting point, tune if time allows)
   - XGBoost
   - SVR
   - DecisionTreeRegressor
   - Linear Regression (naive baseline)
5. **EDA figures first**, same pattern as Phase 1 (§6 there): target distribution histogram, full time-series plot, hourly boxplot, day-of-week boxplot, monthly boxplot, correlation heatmap → all `results/plots/eda_*.png`.
6. Same per-model figure set as Phase 1 (§7 there) for every model: model file, MAE/RMSE/R²/MAPE (csv+json), actual-vs-predicted time-series plot, actual-vs-predicted scatter plot with R² annotated, residual-vs-predicted plot, residual histogram, feature importance bar chart.
7. Fix the known bug: print `test_rmse`, not `train_rmse`.
8. Compile `results/comparison_table.csv` **and** `results/plots/model_comparison_bar.png` (same grouped-bar-chart pattern as Phase 1).
9. Write `ml/load/README.md` covering the leakage issue, the fix, and the comparison summary.

Expected model count: **5-6 models** (leaky baseline + RF/XGB/SVR/DT/Linear on corrected features).

**Running total after Phase 1+2: ~10-12 trained models** — matches the target.

### Phase 2 Verification Gate — do not proceed to Phase 3 until:

- [ ] Same leaky-vs-corrected sanity check as Phase 1: corrected models should show meaningfully lower (more realistic) R² than the leaky Voltage/Current baseline — if not, the leakage fix likely didn't take effect.
- [ ] If corrected-model accuracy is poor, diagnose before accepting: check the lag features actually align correctly with the datetime column (an off-by-one or timezone bug in lag construction is a common silent failure), try adding/removing lag windows, try tuning `n_estimators`/`max_depth`, and re-run. Log every iteration and its effect.
- [ ] Confirm the fixed bug: the printed RMSE in any script output is actually `test_rmse`, not `train_rmse` — check this by eye, not by assuming the code change worked.
- [ ] Visually inspect all plots for correctness (units, legends, no blank/corrupted images).
- [ ] Spot-check a few rows of the lag-feature dataframe by hand against the raw data to confirm `Power(t-1)` etc. are actually the correct prior values, not shifted wrong.

---

## PHASE 3 — XAI (`ml/xai/`)

1. Take the **best corrected model** from Phase 1 (solar) and Phase 2 (load).
2. Run `shap.TreeExplainer` on each (tree-based models only — RF/XGB/DT support this natively).
3. Save, per model: summary (bar) plot, beeswarm/dot plot, dependence plot for the single top feature, one force plot (single prediction), one waterfall plot, and a custom top-feature-contributors table.
4. `ml/xai/README.md`: explain what each plot shows and the top 3-5 recurring important features for load and for solar — this becomes the SHAP part of the paper's Results/Discussion.

### Phase 3 Verification Gate — do not proceed to Phase 4 until:

- [ ] Sanity-check that SHAP values are internally consistent: for a handful of sample predictions, confirm `base_value + sum(shap_values) ≈ model's actual prediction` (a small library-provided check, not optional — a mismatch here usually means the wrong explainer or wrong background dataset was used).
- [ ] Check the **direction** of top feature effects makes physical sense — e.g., higher cloud cover should push solar prediction *down*, higher temperature/hour-of-day around midday should push it *up*. If a top feature's effect direction is backwards or nonsensical, don't file it as a finding — investigate (likely a feature-encoding issue, e.g. a categorical encoded in an unexpected order).
- [ ] Confirm force/waterfall plots were generated for genuinely different example predictions (e.g., a high-solar sunny-noon case and a low-solar cloudy case), not the same row twice by accident.
- [ ] Open every SHAP plot and confirm labels are readable and feature names aren't truncated/garbled.

---

## PHASE 4 — Risk Module (`ml/risk_module/`)

1. Using the corrected best models' backtest residuals from Phase 1 & 2, compute:
   - Global σ_solar, σ_load (baseline version)
   - Bucketed σ (by cloud-cover bucket for solar, by hour-of-day for load) — the recommended upgrade from master context §6.2
2. Run the **k-sensitivity experiment**: k = 1.0, 1.5, 2.0 (add more values if useful) — compute coverage rate and average Safe Surplus (utilization) for each.
3. If multi-step scheduling (Phase 5) ends up being implemented, also compute **per-horizon coverage** (t+1, t+2, t+3, t+4) — flagged in master context §6.7.
4. Save the coverage-vs-utilization table (`.csv`) **and** its chart — coverage % and average Safe Surplus plotted against k, dual-axis or two subplots → `coverage_experiments/k_sensitivity_chart.png`.
5. Once the decision engine (Phase 5) is running, also produce the **Level-3 evaluation figure** from master context §14: a small table/heatmap of Correct-ALLOW / Incorrect-ALLOW / Correct-DENY / Incorrect-DENY counts at the chosen k — this is the figure that shows the risk-aware framework's real payoff, not just forecast accuracy → `coverage_experiments/decision_evaluation.png`.
6. `ml/risk_module/README.md`: state which k was chosen and why, referencing both the coverage chart and the decision-evaluation figure.

### Phase 4 Verification Gate — do not proceed to Phase 5 until:

- [ ] Coverage rate actually increases as k increases (1.0 → 1.5 → 2.0) in the results — if it doesn't move monotonically, something is wrong in the coverage calculation, not a real finding to report as-is.
- [ ] σ_solar and σ_load are neither ~0 (suspicious — check the backtest actually used held-out predictions, not training-set residuals) nor absurdly large relative to the typical predicted values (check for a units mismatch or an outlier-corrupted residual).
- [ ] If bucketed σ (§6.2) was implemented, confirm the buckets with more/harder-to-predict conditions (e.g. overcast) show visibly higher σ than easy conditions (e.g. clear sky) — if all buckets show nearly the same σ, the bucketing likely isn't capturing anything and is worth reconsidering or dropping back to the global-σ baseline for simplicity.
- [ ] The chosen k is stated with a one-line justification tied to the actual coverage numbers (e.g., "k=1.5 chosen: ~89% coverage while retaining reasonable utilization"), not picked arbitrarily.

---

## PHASE 5 — Backend (`backend/`)

1. FastAPI app implementing the endpoint table from master context §12:
   `/predict/solar`, `/predict/load`, `/risk/margin`, `/device/check`, `/schedule/recommend`, `/xai/explanation`, `/action`, `/ingest`.
2. Decision engine = rule-based logic from master context §8 (instantaneous check §8.1, duration-aware check §8.2).
3. Write at least one test reproducing the worked numeric example (§8.3) exactly, to prove the pipeline matches the documented math.
4. **Database: Supabase (Postgres).** Gives built-in realtime subscriptions (dashboard updates live without polling) and auth, and keeps sensor data, predictions, and decision logs in one place instead of split across systems.

   Minimum table schema:
   ```sql
   sensor_readings   (id, device_id, ts, voltage_v, current_a, power_w, temperature_c)
   solar_predictions (id, ts, predicted_kw, safe_kw, sigma, model_version)
   load_predictions  (id, ts, predicted_kw, conservative_kw, sigma, model_version)
   device_requests   (id, ts, device_name, rated_power_kw, duration_hours, priority, decision, safe_surplus_kw, reason)
   user_actions      (id, device_request_id, ts, action)   -- action: accept | reject | manual
   shap_explanations (id, prediction_id, prediction_type, feature_name, contribution_value)
   ```
   Use Supabase's Python client in the FastAPI backend for reads/writes; export any table to CSV for `paper_assets/` when needed (e.g., the full decision log for the Level-3 evaluation table in Phase 4).
5. `backend/README.md`: endpoint list + example request/response for each, plus the schema above.

### Phase 5 Verification Gate — do not proceed to Phase 6 until:

- [ ] The §8.3 worked-example test actually passes and reproduces the exact numbers (0.775 kW surplus → DENY) — not approximately, exactly, since this proves the code matches the documented formulas.
- [ ] Manually test at least 3 edge cases beyond the happy path: Safe Surplus exactly equal to device power (boundary — should ALLOW per the `≥` in §8.1), negative Safe Surplus (should DENY, not crash), and a device duration spanning a Safe-Surplus dip mid-run (§8.2 — should DENY even if the start-time snapshot alone looks fine).
- [ ] Every endpoint tested with a real request via API docs (e.g. FastAPI's `/docs`) — confirm response shape matches what `backend/README.md` claims, not just that it returns 200.
- [ ] Confirm data actually lands correctly in each Supabase table after a test run (check row values, not just "insert didn't error").

---

## PHASE 6 — Firmware (`firmware/`)

### 6.1 Electricity calculation — the math that was missing, spelled out explicitly

This is mains AC, not DC, so a single instantaneous ADC reading is not power — RMS values must be computed from many samples per cycle, and calibration constants must be established before any reading is trustworthy.

1. **Sampling requirement:** Bangladesh mains is 50 Hz, i.e. one cycle = 20 ms. To compute an accurate RMS value, sample the ACS712 (current) and voltage sensor outputs at **well above 50 Hz** — a common practical target is 1-2 kHz (roughly 20-40 samples per cycle), over a window of at least a few full cycles (e.g., 200 ms = 10 cycles) per reading. Document the actual achieved sampling rate in the README — ESP32 ADC + code overhead may not hit the ideal rate, and the real achieved rate matters more than the target.
2. **ACS712 calibration (current):**
   - The ACS712 outputs an analog voltage centered at a zero-current midpoint (commonly ~half of its supply voltage, e.g. ~2.5 V on a 5 V supply — but this varies per unit, so **measure it directly** with no load connected rather than assuming the datasheet value).
   - Sensitivity depends on the specific ACS712 variant in hand (5A / 20A / 30A models have different mV-per-Amp sensitivity — check the exact module's silkscreen/datasheet and record it in the README, since this constant directly determines every current reading).
   - Convert each raw ADC sample → voltage → subtract the measured zero-current midpoint → divide by sensitivity (V/A) → gives instantaneous current.
   - RMS current: `I_rms = sqrt( mean( instantaneous_current² ) )` over the sample window.
3. **Voltage sensor calibration:** whatever module is in hand (resistive-divider type or a transformer/optocoupler-isolated type like ZMPT101B) has its own raw-ADC-to-real-volts scaling constant — determine this by comparing against a known reference (a multimeter reading of the actual mains RMS voltage) rather than trusting a generic datasheet constant, since component tolerances vary. Same RMS formula as current: `V_rms = sqrt( mean( instantaneous_voltage² ) )`.
4. **Power:**
   - **Apparent power** `S = V_rms × I_rms` (in VA) is computable from RMS values alone.
   - **Real power** `P = V_rms × I_rms × cos(φ)` requires the phase angle between the voltage and current waveforms, which needs *synchronized, simultaneous* sampling of both signals (not two separate readings taken at different times). If the firmware samples both ADC channels in the same tight loop, real power can be computed directly as `P = mean( instantaneous_voltage(t) × instantaneous_current(t) )` across the sample window — this is more accurate than the `V_rms × I_rms × cos(φ)` formula and avoids needing to estimate phase angle separately. **Decide and document in the README which approach was actually implemented** (apparent power only vs. true synchronized real power) — this affects how the value should be described in the paper (don't call an apparent-power reading "real power" if phase wasn't actually captured).
5. **Energy (for any cumulative-kWh reporting):** `Energy (kWh) = Σ Power(t) × Δt` — integrate power over time (e.g., trapezoidal or simple rectangular sum using the reading interval as Δt), accumulated since a reset point.
6. **Calibration validation procedure (do this once, document the result):** connect a known load (e.g., an incandescent bulb or resistive heater of known wattage) and compare the firmware's computed power against a reference clamp meter or the load's rated wattage; record the error % in `firmware/README.md`. This validation number is itself worth including in the paper as evidence of hardware measurement accuracy.
7. **DHT22 temperature:** straightforward digital read, no RMS/calibration math needed — just respect its minimum ~2-second read interval.

### 6.2 Firmware build steps

1. ESP32 code implementing the calibrated V_rms/I_rms/Power/Energy pipeline from §6.1, plus DHT22 temperature read.
2. POST readings periodically to `/ingest` (interval should match whatever was decided in §6.1.1 — the *reporting* interval, e.g. every 1-5 minutes, is separate from the internal *sampling* rate used to compute each RMS value).
3. Listen for `/action`-triggered relay commands (2× 4-channel relay modules — plan which channels map to which appliances/device slots).
4. Wiring diagram (sensor + relay + ESP32 pinout) saved as an image → `wiring_diagrams/`.
5. **Safety note, non-negotiable:** ACS712/voltage sensing on live mains must go through properly rated, isolated, enclosed circuitry. Document the isolation approach used before connecting to real household wiring.
6. `firmware/README.md`: wiring summary, achieved sampling rate, calibration constants (zero-offset, sensitivity, voltage scaling) with the source of each, the calibration-validation error %, whether real or apparent power was implemented, and how `/ingest` payloads are formatted.

### Phase 6 Verification Gate — do not proceed to Phase 7 (or start real data collection) until:

- [ ] The known-load calibration test (§6.1.6) has actually been run, and the error % against the reference reading is recorded — if error is high (a rough guideline: >10%), **don't proceed with data collection on this calibration** — recheck the zero-offset measurement, the sensitivity constant, and the wiring, recalibrate, and re-test until error is acceptable and documented as such.
- [ ] Confirm `/ingest` payloads reaching the backend actually contain sane values (e.g., voltage near the expected mains value, not 0 or a wildly wrong number) by checking a handful of real logged rows in Supabase, not just checking the firmware compiled and ran.
- [ ] Confirm the relay actually switches the intended channel when triggered via `/action` (a manual test with a visible load, e.g. a lamp), not just that the HTTP call returns success.
- [ ] Confirm the safety isolation approach was actually implemented as documented, not just planned — this is a physical safety check, not paperwork.

---

## PHASE 7 — Frontend / Dashboard (`frontend/`)

1. Streamlit (fast, recommended default per master context §12) showing: live/predicted solar & load, current Safe Surplus, device request form, ALLOW/DENY result with SHAP + rule-based explanation, ACCEPT/REJECT/MANUAL buttons, and a log/history view.
2. **"Professional" means specifically:** consistent color scheme and typography throughout (not default Streamlit styling untouched), clear axis labels and units on every chart (kW, not unlabeled numbers), a loading/spinner state while predictions are being fetched (not a blank screen), visible error handling if the backend call fails (not a raw stack trace shown to the user), and a layout that doesn't require horizontal scrolling on a normal laptop screen. If using Streamlit, invest in `st.columns`/custom CSS for layout rather than accepting the default vertical stack of every element.
3. `frontend/README.md`: screenshots of each dashboard view — these double as paper figures.

### Phase 7 Verification Gate — do not consider the project done until:

- [ ] Click through every dashboard interaction (device request → decision → explanation → accept/reject) at least once end-to-end and confirm nothing breaks or shows placeholder/lorem-ipsum content.
- [ ] Every chart has axis labels, units, and a title — check by eye, not by assuming the plotting call included them.
- [ ] Test what the dashboard shows when the backend is slow or returns an error — confirm it doesn't just hang or show a raw exception.
- [ ] Have at least one other person (not the builder) try it once and note anything confusing — this project's own principle (human-in-the-loop, explainability) applies to the dashboard's usability too.

---

## PHASE 8 — Real-Data Case Study Integration

1. Once ≥2-4 weeks of ESP32 data have accumulated, re-run the Phase 2 load pipeline on this real dataset as an **independent validation**, not a replacement.
2. Save results in a new `ml/load/case_study_bd/` subfolder, mirroring the same metrics/plots/comparison_table pattern.
3. Write a short comparison in `ml/load/README.md`: how do the BD real-data results compare to the UCI-based results? This section is the paper's strongest defensibility asset (master context §16).

---

## PHASE 9 — Paper Assembly (`paper_assets/`)

1. Pull the best plots from each `ml/*/results/plots/` into `paper_assets/figures/` (final polish pass — consistent style/labels/DPI).
2. Pull the best comparison tables into `paper_assets/tables/` (formatted for direct paper insertion).
3. Copy the disclosure paragraph from `PROJECT_MASTER_CONTEXT.md` §4.3 into `paper_assets/limitations_and_disclosures.md`, updated with the real Phase 8 case-study results once available.
4. At this point, every module's README.md (ml/solar, ml/load, ml/xai, ml/risk_module, backend, firmware, frontend) together form a near-complete first draft of the paper's Methodology + Results sections — the paper writing phase is mostly assembly and prose-polishing, not starting from a blank page.

---

## Summary Checklist

- [ ] Folder structure created (§0)
- [ ] Phase 1 — Solar: ~5-6 models + physical formula, all saved with metrics/plots, **Verification Gate passed**
- [ ] Phase 2 — Load: ~5-6 models, all saved with metrics/plots, **Verification Gate passed**
- [ ] Phase 3 — XAI: SHAP outputs for best solar + best load model, **Verification Gate passed**
- [ ] Phase 4 — Risk module: global + bucketed σ, k-sensitivity table, **Verification Gate passed**
- [ ] Phase 5 — Backend: all 8 endpoints + worked-example test + Supabase schema live, **Verification Gate passed**
- [ ] Phase 6 — Firmware: calibration constants measured + validated against known load, **Verification Gate passed**
- [ ] Phase 7 — Dashboard: all views + screenshots, professional-quality pass, **Verification Gate passed**
- [ ] Phase 8 — Real BD case study integrated once data is collected
- [ ] Phase 9 — Paper assets assembled from all module READMEs
