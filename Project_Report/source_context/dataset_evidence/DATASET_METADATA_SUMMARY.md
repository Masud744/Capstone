# Dataset Metadata and Provenance Summary

This document serves as the authoritative metadata reference for the datasets used in the Solar-Aware HEMS research framework. It provides exact schemas, temporal boundaries, sampling characteristics, and essential academic disclosures.

---

## 1. Primary Datasets Overview

| Property | Solar Dataset | Load Dataset |
|---|---|---|
| **Primary File** | [`Dataset/kaliakair_openmeteo_solar_raw.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/Dataset/kaliakair_openmeteo_solar_raw.csv) | [`Dataset/main_data.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/Dataset/main_data.csv) |
| **Data Origin** | Open-Meteo Historical Weather API | UCI Machine Learning Repository + NASA POWER API |
| **Geographic Location** | Kaliakair, Gazipur, Bangladesh (24.0746° N, 90.2154° E) | Sceaux, Île-de-France, France (48.7764° N, 2.2903° E) |
| **Temporal Span** | January 1, 2020 00:00 to August 15, 2026 23:00 | December 16, 2006 17:00 to November 26, 2010 21:00 |
| **Temporal Resolution** | 1 hour (aggregated/instantaneous) | 1 hour (aggregated from 1-minute native intervals) |
| **Total Record Count** | 58,056 rows | 34,168 rows |
| **Total Features** | 10 raw columns | 17 raw columns |
| **Train/Test Split** | Chronological 80/20 (Train: 46,444 rows; Test: 11,612 rows) | Chronological 80/20 (Train: 26,108 rows; Test: 6,532 rows) |
| **Split Boundary** | Train: 2020-01-01 to 2025-04-19; Test: 2025-04-19 to 2026-08-15 | Train: 2006-12-16 to 2010-02-05; Test: 2010-02-05 to 2010-11-26 |

---

## 2. Solar Dataset Schema (`Dataset/kaliakair_openmeteo_solar_raw.csv`)

### Raw Columns
1. `time` (Timestamp, hourly ISO / localized string)
2. `temperature_2m (°C)` (Ambient temperature at 2m height)
3. `shortwave_radiation (W/m²)` (Total shortwave solar radiation)
4. `direct_radiation (W/m²)` (Direct beam solar radiation)
5. `diffuse_radiation (W/m²)` (Diffuse horizontal solar radiation)
6. `direct_normal_irradiance (W/m²)` (DNI, irradiance normal to solar beam)
7. `global_tilted_irradiance (W/m²)` (GTI, irradiance on a tilted plane)
8. `relative_humidity_2m (%)` (Relative humidity at 2m height)
9. `cloud_cover (%)` (Total cloud cover percentage)
10. `wind_speed_10m (km/h)` (Wind speed at 10m height)

### Solar Target Calculation & Leakage Remediation
- **Synthetic Target Derivation:** Solar generation power ($P_{\text{solar}}$, kW) is synthesized using the standard photovoltaic physics model:
  $$P_{\text{solar}} = \frac{A \times \eta \times G \times [1 - \gamma(T - 25)]}{1000}$$
  where $A = 10\text{ m}^2$ (array area), $\eta = 0.18$ (module efficiency), $\gamma = 0.004\text{ /}^\circ\text{C}$ (temperature coefficient of power), $G = \text{global\_tilted\_irradiance (W/m}^2)$, and $T = \text{temperature\_2m (}^\circ\text{C)}$.
- **Leakage Remediation:** In initial naive models, $GTI$ and $DNI$ were included directly in predictor features, resulting in artificial $R^2 = 1.0$ target leakage. In the corrected benchmark:
  - **Excluded Features:** `global_tilted_irradiance`, `direct_normal_irradiance`.
  - **Valid Predictors:** `temperature_2m`, `shortwave_radiation`, `direct_radiation`, `diffuse_radiation`, `relative_humidity_2m`, `cloud_cover`, `wind_speed_10m`, and cyclical time encodings (`hour_sin`, `hour_cos`, `month_sin`, `month_cos`).

---

## 3. Load Dataset Schema (`Dataset/main_data.csv`)

### Raw Columns
1. `DateTime` (Timestamp, hourly string)
2. `Global_active_power` (Household active power, kW — **Target Variable**)
3. `Global_reactive_power` (Household reactive power, kvar)
4. `Voltage` (Averaged AC line voltage, V)
5. `Global_intensity` (Averaged current intensity, A)
6. `Sub_metering_1` (Kitchen sub-metering active energy, watt-hours)
7. `Sub_metering_2` (Laundry room sub-metering active energy, watt-hours)
8. `Sub_metering_3` (Electric water-heater and AC sub-metering active energy, watt-hours)
9. `YEAR` (Calendar year: 2006 to 2010)
10. `MO` (Calendar month: 1 to 12)
11. `DY` (Calendar day of month: 1 to 31)
12. `HR` (Hour of day: 0 to 23)
13. `T2M` (NASA POWER 2-meter air temperature, °C)
14. `QV2M` (NASA POWER specific humidity at 2m, g/kg)
15. `WS10M` (NASA POWER wind speed at 10m, m/s)
16. `PRECTOTCORR` (NASA POWER corrected precipitation, mm/hr)
17. `ALLSKY_SFC_UV_INDEX` (NASA POWER all-sky UV index)

### Load Target & Leakage Remediation
- **Target Variable:** `Global_active_power` ($P_{\text{load}}$, kW).
- **Leakage Remediation:** Naive models previously included same-hour $Global\_intensity$, $Global\_reactive\_power$, $Voltage$, and same-hour $Sub\_metering\_1..3$, producing an artificial $R^2 = 0.9993$. In the corrected benchmark:
  - **Strictly Excluded Predictors:** `Global_intensity`, `Global_reactive_power`, `Voltage`, same-hour `Sub_metering_1`, `Sub_metering_2`, `Sub_metering_3`.
  - **Engineered Lag & Rolling Features:** $P_{\text{lag\_1}}, P_{\text{lag\_2}}, P_{\text{lag\_24}}, P_{\text{lag\_168}}$ (1h, 2h, 24h, 168h lags of active power), $P_{\text{rolling\_mean\_24}}, P_{\text{rolling\_std\_24}}$ (24-hour rolling window statistics computed strictly over preceding observations), calendar indicators (`hour_sin`, `hour_cos`, `dayofweek`, `is_weekend`, `month`), and NASA POWER weather variables (`T2M`, `QV2M`, `WS10M`, `PRECTOTCORR`, `ALLSKY_SFC_UV_INDEX`).

---

## 4. Key Academic Disclosures & Dataset Boundaries

1. **Non-Co-location:**
   - The solar dataset originates from Kaliakair, Bangladesh ($24.07^\circ\text{N}, 90.22^\circ\text{E}$), whereas the load dataset originates from Sceaux, France ($48.78^\circ\text{N}, 2.29^\circ\text{E}$).
   - The two locations have distinct climate regimes (humid subtropical monsoon vs. temperate oceanic) and behavioral routines.
2. **Temporal Disjointness:**
   - The load data spans 2006–2010, while the solar data spans 2020–2026. There is zero historical calendar overlap.
3. **Synthetic Pairing vs. Real-World Execution:**
   - The offline risk evaluation simulates joint operation on 176 synthetic pairs aligned by calendar month, day, and hour.
   - Live hardware execution on the ESP32 physical prototype captures real co-located AC voltage, current, power, and DHT22 temperature/humidity at the actual deployment site.
