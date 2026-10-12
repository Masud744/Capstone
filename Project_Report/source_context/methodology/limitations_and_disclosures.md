# Limitations and Disclosures

> **Project:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework (Solar-Aware HEMS)  
> **Status:** Draft — to be updated with real results from Phase 8 (BD case study)

## Dataset Provenance (from PROJECT_MASTER_CONTEXT §4.3)

The load-forecasting methodology is developed and validated on the UCI benchmark dataset (Sceaux, France, 2006–2010) due to the absence of a comparable public household-level smart-meter dataset for Bangladesh. Results should be read as **methodology validation**, not as region-specific consumption claims. The risk-aware decision framework itself is dataset-agnostic and generalizes to any household load/solar pair. Load and solar data are not temporally co-located; their integration is a **simulated/synthetic pairing** via hour-of-day and month alignment, not a real matched time series — this is disclosed rather than presented as a genuine joint measurement.

## Forecast vs. Reanalysis Data

*(To be confirmed)* Whether the Open-Meteo solar irradiance data used for backtesting (`kaliakair_openmeteo_solar_raw.csv`) is from the forecast product or the historical/reanalysis product. If reanalysis, σ_solar estimated from this data represents a **lower bound** on real-world forecast uncertainty.

## Hardware Sensing & Empirical Bench Validation

Hardware evaluation is conducted on an ESP32 edge microcontroller with a ZMPT101B voltage transformer and an ACS712-20A Hall-effect current sensor (with a $10\text{k}\Omega / 15\text{k}\Omega$ passive divider):
- **Direct Measurements:** Bench True-RMS multimeter measurements recorded mains AC voltage $V \approx 226\text{ V}$ and load current $I \approx 0.28\text{ A}$ for a connected Walton WTF9M3 table fan (manufacturer nameplate rated active power $60\text{ W}$). Calculated apparent power is $S = 63.28\text{ VA}$ (operating power factor is unmeasured).
- **Voltage Scaling & Recorded Telemetry:** Voltage calibration factor $K_V = 0.619060\text{ V/count}$ (derived against a $225.00\text{ V}$ multimeter calibration reference from unrounded raw burst swing) achieved live ESP32 telemetry reading $V_{\text{ESP32}} = 228.16\text{ V}$ ($1.40\%$ post-calibration observational difference relative to the $225.00\text{ V}$ calibration reference; $0.96\%$ cross-session observational difference relative to the later $\approx 226\text{ V}$ multimeter observation; neither comparison was synchronously data-logged). Quiescent zero offsets ($V_{\text{zero}} = 2539.65, I_{\text{zero}} = 2537.18$ counts) were measured across 3000 ms burst sampling with all relays de-energized.
- **Hardware Quantization Limitation:** The ACS712-20A sensor ($100\text{ mV/A}$ nominal) stepped down via the $0.600$ resistor divider yields an effective pin sensitivity of $60\text{ mV/A}$ and a 12-bit ADC quantization resolution of $13.43\text{ mA/count}$. Sub-ampere appliances ($0.28\text{ A}$) operate with an ADC swing of $\approx \pm 29.5\text{ counts}$ over the 4096-count scale. While safely above the $50\text{ mA}$ software noise cutoff, sub-ampere current resolution represents a hardware precision boundary. Current sensing operates on nominal datasheet sensitivity pending precision power-analyzer calibration.
