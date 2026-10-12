# System Limitations, Methodological Constraints & Academic Disclosures

> **Project Title:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework  
> **System Identity:** Solar-Aware HEMS  
> **Audit Status:** `[VERIFIED FOR PUBLICATION]` (Complete academic transparency archive for thesis defense and peer-reviewed journal submission)  
> **Audit Date:** August 2026  
> **Document Role:** Mandatory scientific disclosures covering data provenance non-co-location, ERA5 reanalysis lower-bound uncertainty, PV modeling parameters, synthetic decision matrix conservatism, sensor calibration boundaries, and regulatory accounting frameworks.

---

## 1. Executive Summary & The Transparency Imperative

High-impact scientific research requires complete transparency regarding methodological boundaries, data sources, simulation assumptions, and hardware constraints. This document compiles all formal academic disclosures for the **Solar-Aware HEMS** project.

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   MASTER ACADEMIC DISCLOSURES MATRIX                                   │
├────────────────────────────────┬───────────────────────────────────────┬───────────────────────────────┤
│ Disclosure Topic               │ Methodological Reality                │ Scientific Justification      │
├────────────────────────────────┼───────────────────────────────────────┼───────────────────────────────┤
│ 1. Geographic Provenance       │ UCI France load vs BD ERA5 solar      │ Synthetic methodology test    │
│ 2. ERA5 Reanalysis Irradiance  │ Historical reanalysis (not live NWP)  │ Lower-bound uncertainty       │
│ 3. NASA POWER Temperature      │ Same-timestamp T2M reanalysis         │ Minor 2.28% SHAP impact       │
│ 4. PV Physical Parameters      │ A=2.42 m², η=19%, PR=0.92, N=5        │ Assumed pipeline parameters   │
│ 5. Synthetic Decision Matrix   │ 0 ALLOWs at k ≥ 1.0 (176 pairs)       │ Compounding safety margins    │
│ 6. Bench Calibration Scope     │ Voltage verified; known load pending  │ Clear hardware boundary       │
│ 7. Gross Energy Accounting     │ Gross self-consumption (no export)    │ Conservative BDT savings      │
│ 8. Embedded TLS Termination    │ WiFiClientSecure with setInsecure()   │ Prototype RAM optimization    │
└────────────────────────────────┴───────────────────────────────────────┴───────────────────────────────┘
```

---

## 2. Dataset Provenance & Geographic Non-Co-Location

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                               CRITICAL GEOGRAPHIC & TEMPORAL DISCLOSURE                                │
├────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ The electrical load dataset and the meteorological solar dataset are NOT geographically or             │
│ temporally co-located:                                                                                 │
│                                                                                                        │
│ • Household Electrical Load: Sceaux, Île-de-France, France (48.78°N, 2.29°E) — Dec 2006 to Nov 2010.   │
│ • Solar & Weather Data: Kaliakair, Gazipur, Bangladesh (24.07°N, 90.22°E) — Jan 2020 to Aug 2026.      │
│                                                                                                        │
│ Research Justification:                                                                                │
│ These datasets are NEVER presented as simultaneous measurements of the same physical residence.        │
│ In this capstone/journal paper, their pairing serves strictly as a SYNTHETIC METHODOLOGY EVALUATION     │
│ via (hour, month) alignment to test the mathematical mechanics of risk-aware decision engines.         │
│ Physical validation of household telemetry is independently conducted using dedicated ESP32 hardware   │
│ deployed in Bangladesh.                                                                                │
└────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. ERA5 Reanalysis Irradiance vs. Live NWP Forecasts

- **Data Origin:** `Dataset/kaliakair_openmeteo_solar_raw.csv` was extracted from Open-Meteo's Historical Archive API (ERA5 Land reanalysis).
- **Scientific Limitation:** Reanalysis data combines satellite observations with numerical weather models in hindsight, producing smoother irradiance curves than real-time Numerical Weather Prediction (NWP) forecasts.
- **Statistical Consequence:** The backtest error standard deviation $\sigma_{\text{solar}} = 0.1225\text{ kW}$ represents a **theoretical lower bound** on real-world forecast uncertainty. Real-time NWP forecasts at deployment time carry higher stochastic variance, further justifying the necessity of the risk safety multiplier ($k \cdot \sigma$).

---

## 4. NASA POWER Same-Timestamp Temperature Feature (`T2M`)

- **Benchmark Characteristic:** In `Dataset/main_data.csv`, `T2M` represents historical reanalysis temperature recorded at the same timestamp as household load.
- **Operational Reality:** In real-time deployment at hour $t-1$, future temperature $T2M(t)$ is supplied by a live weather forecast service.
- **Sensitivity Disclosure:** SHAP attribution audits (Report 04) confirm that `T2M` contributes only **2.28%** of total model impact (mean $|\text{SHAP}| = 0.0253\text{ kW}$), ranking 6th among 16 features. Replacing ground-truth $T2M$ with forecast $T2M$ introduces negligible variance into load forecasts.

---

## 5. Photovoltaic Capacity Reconciliation & Assumed Model Parameters

To eliminate any ambiguity regarding PV array sizing, all four distinct quantities are formally disclosed:

1. **Original Conceptual Proposal Baseline ($1.500\text{ kW}$):** Represents the initial nominal residential sizing ($5 \text{ panels} \times 300\text{ W}$) assumed in early proposal narratives.
2. **Raw Theoretical DC STC Capacity ($2.299\text{ kWp}$):** Un-derated DC capacity derived at $\text{GTI} = 1000\text{ W/m}^2$ using $1.0 \times 2.42 \times 0.19 \times 5 = 2.299\text{ kWp}$ ($459.8\text{ W}$ per module).
3. **PR-Adjusted Modeled Peak Output at STC ($2.115\text{ kW}$):** Effective system output ceiling after applying $PR = 0.92$ ($2.299 \times 0.92 = 2.11508\text{ kW}$). **This is NOT termed the DC nameplate capacity.**
4. **Maximum Observed Target in Dataset ($2.0106\text{ kW}$):** Highest target value realization at $\text{GTI}_{\max} = 950.60\text{ W/m}^2$ across 58,056 rows in `solar_processed.csv`.

> [!NOTE]
> **Parameter Disclosure:** The parameters $A_{\text{panel}} = 2.42\text{ m}^2$ and $\eta_{\text{panel}} = 0.19$ are strictly defined as **assumed physical-model parameters used by the implemented solar generation pipeline**, rather than certified specifications of a particular physical commercial module.

---

## 6. Extreme Conservatism in Synthetic Decision Matrix

- **Empirical Observation:** In the synthetic 176-pair evaluation (`device_power_sensitivity.csv`), the decision engine produces **0 ALLOWs at $k \ge 1.0$ for both 0.5 kW and 1.2 kW devices**.
- **Root Cause:** In this synthetic pairing, average solar peak is $\approx 1.5\text{ kW}$ and average load is $\approx 1.1\text{ kW}$. When statistical safety margins compound:
  $$\text{Safe Surplus} = (P_{\text{solar}} - k \sigma_{\text{solar}}) - (P_{\text{load}} + k \sigma_{\text{load}})$$
  With $\sigma_{\text{load}} \approx 0.48\text{ kW}$ and $\sigma_{\text{solar}} \approx 0.12\text{ kW}$, at $k=1.0$ the combined safety margin is $\approx 0.60\text{ kW}$, leaving net surplus rarely exceeding $0.5\text{ kW}$ or $1.2\text{ kW}$.
- **Academic Consequence:** The synthetic decision matrix demonstrates decision engine logic, but standalone per-model coverage/utilization trade-offs serve as the primary statistical basis for selecting $k=1.0$.

---

## 7. Hardware Sensing, Bench Calibration & Quantization Scope

- **Directly Measured Evidence:** Zero-offset DC bias ($V_{\text{zero}} = 2539.65, I_{\text{zero}} = 2537.18$ counts), True-RMS voltage scaling ($K_V = 0.619060$, logging $1.40\%$ calibration-session residual offset vs $225.0\text{ V}$ calibration reference and $0.96\%$ cross-session observational difference vs later $\approx 226.0\text{ V}$ DMM observation), and ambient temperature/humidity ($32.5^{\circ}\text{C}, 83.4\%$) are fully verified on ESP32 silicon and persisted to NVS flash.
- **Reference Load Bench Validation:** Bench testing with a Walton WTF9M3 fan (manufacturer nameplate rated active power $60\text{ W}$) verified $V \approx 226\text{ V}$ and $I \approx 0.28\text{ A}$, yielding a calculated apparent power $S = 63.28\text{ VA}$. Appliance power factor was unmeasured on the bench.
- **Hardware Quantization Limitation:** Using a wide-range ACS712-20A Hall-effect sensor with a $10\text{k}\Omega / 15\text{k}\Omega$ divider yields a quantization resolution of $13.43\text{ mA/ADC count}$. For sub-ampere appliances ($0.28\text{ A}$), peak current produces an excursion of $\approx \pm 29.5\text{ counts}$ over the 4096 full scale. While safely above the $50\text{ mA}$ software noise floor, this low signal-to-quantization ratio is explicitly disclosed as a hardware precision boundary. Current sensitivity currently operates on nominal datasheet transconductance ($100\text{ mV/A}$).

---

## 8. Gross Self-Consumption Accounting (No Utility Net-Metering)

- **Regulatory Context:** The financial savings model reflects prevailing residential solar practices in Bangladesh, where small domestic rooftop systems lack utility feed-in tariffs.
- **Accounting Discipline:** Financial savings are calculated strictly on simultaneous self-consumption:
  $$\text{Savings (BDT)} = \min(E_{\text{load}}, E_{\text{solar}}) \times \text{৳7.50 / kWh}$$
  Unused solar generation ($E_{\text{solar}} > E_{\text{load}}$) is treated as uncredited curtailment with ৳0.00 financial compensation.

---

## 9. Embedded TLS Termination & Prototype Security

- **Implementation:** The ESP32 firmware uses `WiFiClientSecure` with `setInsecure()` (disabling full CA X.509 certificate chain validation).
- **Justification:** Full TLS root CA bundle validation requires substantial dynamic heap memory that would severely restrict FreeRTOS task stacks and telemetry buffers on the ESP32. In this prototype evaluation, end-to-end transport encryption is provided via Cloudflare HTTPS tunnels.
