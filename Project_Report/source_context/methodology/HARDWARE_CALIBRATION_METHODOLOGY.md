# Hardware Sensing & Calibration Methodology

> **Project:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework (Solar-Aware HEMS)  
> **Document Role:** Authoritative hardware sensing, ADC signal conditioning, transfer functions, and experimental multi-stage calibration protocol specification.

---

## 1. Physical Sensing Architecture & Mathematical Formulations

The Home Energy Management System (HEMS) evaluation prototype implements high-frequency synchronized electrical telemetry at the aggregate household AC mains connection point ($230\text{ V AC}, 50\text{ Hz}$). The sensing frontend comprises a dedicated voltage transformer module, a Hall-effect linear current sensor, an analog signal conditioning network, and the internal 12-bit SAR Analog-to-Digital Converter (ADC1) of the ESP32 microcontroller.

### 1.0 Physical DC Power Supply & Common Ground Topology
```
[230V AC Mains] ──► [7.5V AC-DC Adapter] ──► [PJ-102A DC Jack] ──► [Buck Converter (5V Regulated)]
                                                                           │
       ┌───────────────────────────────────────────────────────────────────┴────────────────────────────────────┐
       ▼ (+5V Regulated Rail)                                                                                   ▼ (Common Ground)
 • ESP32 DevKit VIN / 5V input                                                            • Unified Common Ground reference
 • ACS712-20A VCC (Pin 1)                                                                   shared across ESP32, ACS712,
 • ZMPT101B VCC                                                                             ZMPT101B, DHT22, dividers, and
 • 2x 4-Channel Relay Modules (JD-VCC / VCC)                                                relay module logic.
```

### 1.1 Analog Sensing & Synchronous Telemetry Topology
```
  AC Mains Feed (230V, 50Hz)
      │
      ├──────────────────────────────┐
      ▼                              ▼
┌──────────────┐             ┌──────────────┐
│   ZMPT101B   │             │  ACS712-20A  │
│ Voltage Sens │             │ Current Sens │
│  (Micro PT)  │             │ (Hall-Effect)│
└──────┬───────┘             └──────┬───────┘
       │ V_out(t)                   │ V_out(t) (5V Level)
       │                            ▼
       │                     ┌──────────────┐
       │                     │ 10kΩ / 15kΩ  │
       │                     │ Res. Divider │ (Ratio = 0.600)
       │                     └──────┬───────┘
       │                            │ V_pin(t) (≤3.0V)
       ▼                            ▼
  ESP32 GPIO 35                ESP32 GPIO 34
  (ADC1_CH7)                   (ADC1_CH6)
       │                            │
       └──────────────┬─────────────┘
                      ▼
            ESP32 Core 1 Sampling
          (~1.5 kHz Synchronous Loop)
                      │
                      ▼
         Discrete-Time RMS & Power:
        V_RMS, I_RMS, P_real, PF, E(t)
```

---

### 1.1 ZMPT101B Voltage Measurement Model

The ZMPT101B module employs a micro-precision potential transformer coupled with an onboard LM358 operational amplifier circuit configured as an active bandpass/biasing stage. The module outputs an analog AC voltage centered around a DC operating bias $V_{\text{bias}} \approx 2.05\text{ V}$.

For each discrete ADC sample $k \in \{1, 2, \dots, N\}$ captured on GPIO 35 (`ADC1_CH7`):

$$v_{\text{inst}}[k] = \left(\text{ADC}_V[k] - V_{\text{zero}}\right) \times K_V$$

Where:
- $\text{ADC}_V[k] \in [0, 4095]$ is the raw 12-bit quantized integer from the ADC.
- $V_{\text{zero}}$ is the empirically determined quiescent zero-voltage offset (in ADC counts).
- $K_V$ is the calibrated voltage scaling factor (in $\text{Volts AC / ADC count}$).

The True-RMS mains voltage is computed across a rectangular sampling window of $T_{\text{window}} = 200\text{ ms}$ (corresponding to exactly 10 complete $50\text{ Hz}$ mains cycles):

$$V_{\text{RMS}} = K_V \times \sqrt{\frac{1}{N} \sum_{k=1}^N \left(\text{ADC}_V[k] - V_{\text{zero}}\right)^2}$$

---

### 1.2 ACS712 Current Measurement Model

The ACS712-20A is a fully integrated, Hall-effect-based linear current sensor IC. The load current flows directly through the low-resistance internal copper conduction path ($1.2\text{ m}\Omega$), generating a magnetic field that is converted into a proportional output voltage by the internal Hall element and differential amplifier.

#### Physical Signal Conditioning
- The ACS712 operates from a regulated $V_{CC} = 5.0\text{ V DC}$ supply, producing a nominal quiescent zero-current output of $V_{\text{out, zero}} = \frac{V_{CC}}{2} = 2.50\text{ V}$.
- To protect the ESP32 input pin ($3.3\text{ V}$ maximum allowable input), a passive resistive voltage divider ($R_1 = 10\text{ k}\Omega$ series, $R_2 = 15\text{ k}\Omega$ to GND) steps down the output voltage:

$$R_{\text{divider}} = \frac{R_2}{R_1 + R_2} = \frac{15\text{ k}\Omega}{10\text{ k}\Omega + 15\text{ k}\Omega} = 0.600$$

#### Analytical Transfer Equation
The quantized voltage at the ESP32 ADC pin (GPIO 34, `ADC1_CH6`) relates to the primary load current $i(t)$ as:

$$V_{\text{pin}}(t) = \left(V_{\text{out, zero}} + S_{\text{sensor}} \cdot i(t)\right) \times R_{\text{divider}}$$

Where:
- $S_{\text{sensor}}$ is the physical current sensor sensitivity (nominally $0.100\text{ V/A} = 100\text{ mV/A}$ for the 20A variant).
- $V_{\text{LSB}} = \frac{V_{\text{REF}}}{N_{\text{ADC\_MAX}}} = \frac{3.30\text{ V}}{4095} = 0.80586\text{ mV/count}$ is the ADC quantization step.

The instantaneous reconstructed current $i_{\text{inst}}[k]$ is:

$$i_{\text{inst}}[k] = \left(\text{ADC}_I[k] - I_{\text{zero}}\right) \times \left[\frac{V_{\text{REF}}}{N_{\text{ADC\_MAX}} \cdot R_{\text{divider}} \cdot S_I}\right]$$

The True-RMS AC current is computed across the $200\text{ ms}$ sampling window:

$$I_{\text{RMS}} = \left[\frac{V_{\text{REF}}}{N_{\text{ADC\_MAX}} \cdot R_{\text{divider}} \cdot S_I}\right] \times \sqrt{\frac{1}{N} \sum_{k=1}^N \left(\text{ADC}_I[k] - I_{\text{zero}}\right)^2}$$

---

### 1.3 Synchronized Power & Energy Integration

Because voltage and current are sampled synchronously in the same loop execution on ESP32 Core 1, instantaneous real power is computed without phase approximation:

$$P_{\text{real}} = \frac{1}{N} \sum_{k=1}^N v_{\text{inst}}[k] \cdot i_{\text{inst}}[k] \quad \text{[Watts]}$$

$$S_{\text{apparent}} = V_{\text{RMS}} \times I_{\text{RMS}} \quad \text{[Volt-Amperes]}$$

$$\text{Power Factor (PF)} = \cos \varphi = \frac{P_{\text{real}}}{S_{\text{apparent}}} \quad (\text{clamped to } [-1.0, +1.0])$$

Continuous electrical energy is accumulated via trapezoidal Riemann integration over discrete telemetry periods $\Delta t_m$:

$$E(t) = \sum_{m=1}^M \frac{P_{\text{real}}[m] \cdot \Delta t_m}{3600 \times 1000} \quad \text{[kWh]}$$

---

## 2. Four-Tier Academic Classification of Sensing Parameters

To maintain strict academic data honesty, every parameter utilized in the sensing pipeline is categorized according to its empirical provenance:
1. **Directly Measured Physical Evidence:** Quantities obtained directly from physical instruments (multimeter, physical ADC burst sampling, or calibrated digital sensors).
2. **Manufacturer Specifications:** Nominal device ratings, component tolerances, or nameplate values from hardware datasheets.
3. **Deterministic Calculations:** Mathematical derivations directly computed from measured physical evidence and established transfer functions.
4. **Inferred / Theoretical Values:** Theoretical baselines or pending physical measurements requiring explicit disclosure.

| Provenance Tier | Parameter / Symbol | Value | Units | Provenance & Measurement Basis |
|---|---|---|---|---|
| **Tier 1: Directly Measured** | $V_{\text{mains, cal\_ref}}$ | **`225.00`** | $\text{V AC RMS}$ | Direct reference measurement at bench socket using True-RMS multimeter for Stage 2 voltage calibration |
| **Tier 1: Directly Measured** | $V_{\text{mains, val\_obs}}$ | **`226.00`** | $\text{V AC RMS}$ | Direct reference observation at bench socket using True-RMS multimeter during Stage 3/4 appliance validation |
| **Tier 1: Directly Measured** | $I_{\text{load, multimeter}}$ | **`0.28`** | $\text{A AC RMS}$ | Direct reference current measured with multimeter in series with Walton WTF9M3 fan load |
| **Tier 1: Directly Measured** | $V_{\text{zero}}$ | **`2539.65`** | counts | Arithmetic mean from physical 3000 ms burst ADC sampling on GPIO 35 ($\approx 2.046\text{ V DC}$) |
| **Tier 1: Directly Measured** | $I_{\text{zero}}$ | **`2537.18`** | counts | Arithmetic mean from physical 3000 ms burst ADC sampling on GPIO 34 (relays de-energized, $\approx 2.044\text{ V DC}$) |
| **Tier 1: Directly Measured** | $V_{\text{ESP32, live}}$ | **`228.16`** | $\text{V AC RMS}$ | Live ESP32 telemetry reading ($K_V = 0.619060$) |
| **Tier 1: Directly Measured** | $T_{\text{ambient}}, H_{\text{ambient}}$ | **`32.50, 83.40`** | $^{\circ}\text{C}, \%$ | Live physical DHT22 indoor sensor telemetry on GPIO 4 |
| **Tier 2: Manufacturer Spec** | $P_{\text{fan, rated}}$ | `60.0` | $\text{W}$ | Walton WTF9M3 table/stand fan manufacturer nameplate rated active power |
| **Tier 2: Manufacturer Spec** | $S_{\text{nominal}}$ | `0.100` | $\text{V/A}$ | ACS712ELCTR-20A-T datasheet nominal sensitivity ($100\text{ mV/A}$) |
| **Tier 2: Nominal Firmware Const**| $V_{\text{REF}}$ | `3.30` | $\text{V}$ | Nominal firmware scaling constant (ESP32 3.3V operating baseline; uncalibrated via eFuse/DMM) |
| **Tier 2: Nominal Firmware Const**| $N_{\text{ADC\_MAX}}$ | `4095` | counts | 12-bit ADC quantization ceiling ($2^{12}-1$) |
| **Tier 2: Manufacturer Spec** | $R_1, R_2$ | `10.0, 15.0` | $\text{k}\Omega$ | Passive metal-film resistor nominal values ($\pm 1\%$ tolerance) |
| **Tier 2: Nominal Firmware Const**| $T_{\text{window}}$ | `200` | $\text{ms}$ | Sampling window duration (exactly 10 complete $50\text{ Hz}$ AC mains cycles) |
| **Tier 2: Nominal Firmware Const**| $I_{\text{cutoff}}$ | `0.050` | $\text{A}$ | Software noise floor threshold ($50\text{ mA}$) |
| **Tier 3: Deterministic Calc** | $S_{\text{apparent, bench}}$ | **`63.28`** | $\text{VA}$ | Deterministic apparent power: $S = V_{\text{mains, val\_obs}} \times I_{\text{load, multimeter}} = 226.0\text{ V} \times 0.28\text{ A}$ |
| **Tier 3: Deterministic Calc** | $R_{\text{divider}}$ | **`0.600`** | unitless | Resistor divider ratio: $\frac{R_2}{R_1 + R_2} = \frac{15\text{k}\Omega}{10\text{k}\Omega + 15\text{k}\Omega}$ |
| **Tier 3: Deterministic Calc** | $S_{\text{eff}}$ | **`0.060`** | $\text{V/A}$ | Effective sensitivity at pin: $S_{\text{nominal}} \times R_{\text{divider}} = 0.100\text{ V/A} \times 0.600 = 60.0\text{ mV/A}$ |
| **Tier 3: Deterministic Calc** | $\Delta I_{\text{quant}}$ | **`13.43`** | $\text{mA/count}$ | Quantization resolution: $\frac{V_{\text{REF}} / 4095}{S_{\text{eff}}} = \frac{3.30\text{ V} / 4095}{0.060\text{ V/A}}$ |
| **Tier 3: Deterministic Calc** | $K_V$ | **`0.619060`** | $\text{V/count}$ | Voltage scale multiplier derived from unrounded raw burst swing: $K_{V\text{, test}} \times \frac{225.00000\text{ V}}{284.08388\text{ V}}$ |
| **Tier 3: Deterministic Calc** | $\text{Delta}_{V\text{, cal}}$ | **`1.40%`** | $\%$ | Calibration-session residual offset vs 225.00V reference: $\frac{|228.16 - 225.00|}{225.00} \times 100\%$ |
| **Tier 3: Deterministic Calc** | $\text{Delta}_{V\text{, val}}$ | **`0.96%`** | $\%$ | Cross-session observational difference vs later ~226.00V DMM reading: $\frac{|228.16 - 226.00|}{226.00} \times 100\%$ |
| **Tier 4: Inferred / Unmeasured**| $\text{PF}_{\text{fan}}$ | *Unmeasured* | unitless | Rated active power / measured apparent power ratio: $P_{\text{rated}}/S_{\text{measured}} = \frac{60.0\text{ W}}{63.28\text{ VA}} \approx 0.948$; operating PF is unmeasured |
| **Tier 4: Inferred / Baseline** | $P_{\text{ESP32, live}}$ | *Pending Log* | $\text{W}$ | Synchronized instantaneous real power $P = \text{mean}(v \cdot i)$ implemented in firmware |
| **Tier 4: Inferred / Baseline** | $S_I$ (Empirical) | `0.100` | $\text{V/A}$ | Current channel operates on nominal datasheet sensitivity pending active bench clamp recalibration |

---

## 3. Multi-Stage Experimental Calibration Protocol

The hardware calibration is executed in a sequential, multi-stage protocol to eliminate inter-parameter dependencies. Calibrated parameters are saved to the ESP32 Non-Volatile Storage (NVS) flash partition (`hems_cal` namespace) and automatically restored upon system boot.

```mermaid
flowchart TD
    S0["Start Hardware Setup"] --> S1["Stage 1: Quiescent Zero Calibration (CAL_ZERO)<br>• Force all 4 load relays OFF<br>• Sample GPIO 35 & 34 for 3000 ms<br>• Calculate mean V_zero and I_zero<br>• Save to NVS → Status: ZERO_CALIBRATED"]
    S1 --> S2["Stage 2: Voltage Scale Calibration (SET_VCAL)<br>• Measure mains AC voltage with True-RMS Multimeter (225.00V)<br>• Calculate K_V = K_V,init × (225.00V / V_live)<br>• Persist K_V to NVS → Status: VOLTAGE_CALIBRATED"]
    S2 --> S3["Stage 3: Current Sensitivity Configuration (SET_SENS)<br>• Configure S_I = 0.100 V/A for ACS712-20A<br>• Measure True-RMS AC load current with multimeter (~0.28A)<br>• Empirical ACS712 sensitivity calibration pending"]
    S3 --> S4["Stage 4: Appliance Power Characterization<br>• Compute apparent power S = 63.28 VA<br>• Real power implemented; independent benchmark pending<br>• Disclose 13.43 mA/count quantization boundary"]
```

---

### 3.1 Stage 1: Zero-Offset Calibration (`CAL_ZERO`)

1. **Safety Interlock:** All 4 relay channels are commanded `OFF`. A settling delay of $400\text{ ms}$ is enforced to guarantee that mechanical relay contacts are de-energized.
2. **Burst Sampling:** The ESP32 executes continuous sampling on GPIO 35 and GPIO 34 for $T_{\text{cal}} = 3000\text{ ms}$ at $\sim 1\text{ ms}$ sample intervals ($N \approx 2600\text{–}3000$ discrete samples).
3. **Offset Calculation:**

$$V_{\text{zero}} = \frac{1}{N} \sum_{k=1}^N \text{ADC}_V[k] = 2539.65\text{ counts} \quad (2.046\text{ V DC})$$

$$I_{\text{zero}} = \frac{1}{N} \sum_{k=1}^N \text{ADC}_I[k] = 2537.18\text{ counts} \quad (2.044\text{ V DC})$$

4. **Persistence:** $V_{\text{zero}}$ and $I_{\text{zero}}$ are written to NVS flash. The calibration state transitions to `ZERO_CALIBRATED`.

---

### 3.2 Stage 2: True-RMS Voltage Scaling Calibration (`SET_VCAL`)

1. **Calibration Reference Measurement:** The AC mains supply line was measured with a calibrated physical True-RMS multimeter at the bench during the initial Stage 2 calibration session:

$$V_{\text{reference, cal}} = \mathbf{225.00\text{ V AC RMS}}$$

2. **Scaling Derivation & Exact Mathematical Reproducibility:**
   - Pre-calibration test factor in firmware: $K_{V\text{, test}} = 0.781622\text{ V/count}$.
   - Unrounded raw ESP32 measurement during test burst: $V_{\text{measured, raw}} = 284.08388\text{ V AC RMS}$ (displayed on serial monitor as rounded $284.08\text{ V}$).
   - Underlying raw RMS ADC sample count swing over the $200\text{ ms}$ window (10 complete $50\text{ Hz}$ cycles):

$$\text{ADC}_{\text{RMS\_swing}} = \frac{V_{\text{measured, raw}}}{K_{V\text{, test}}} = \frac{284.08388\text{ V}}{0.781622\text{ V/count}} = 363.45427\text{ counts RMS}$$

   - Calibrated voltage multiplier $K_V$ derived to 6 decimal places:

$$K_{V\text{, calibrated}} = \frac{V_{\text{reference, cal}}}{\text{ADC}_{\text{RMS\_swing}}} = \frac{225.00000\text{ V}}{363.45427\text{ counts}} = 0.781622 \times \frac{225.00000\text{ V}}{284.08388\text{ V}} = \mathbf{0.619060\text{ V/count}}$$

   > [!NOTE]
   > **Rounding Precision Note:** If evaluated using the 2-decimal rounded serial printout value ($284.08\text{ V}$), the formula yields $0.781622 \times \frac{225.00}{284.08} = 0.619068\text{ V/count}$. The persisted firmware constant $K_V = 0.619060\text{ V/count}$ retains the exact full-precision floating-point quotient from the 363.45427 raw count swing.

3. **Validation Telemetry & Error Metrics:**
   Upon persisting $K_V = 0.619060$ to NVS flash namespace `"hems_cal"`, live ESP32 telemetry recorded $V_{\text{ESP32, live}} = \mathbf{228.16\text{ V AC RMS}}$ (Supabase row #836).
   
   - **Calibration-Session Residual Offset (Session 1):**
     $$\text{Delta}_{V\text{, cal}} = \frac{|228.16\text{ V} - 225.00\text{ V}|}{225.00\text{ V}} \times 100\% = \mathbf{1.40\%}$$

   - **Cross-Session Observational Comparison (Session 2):** During a subsequent appliance testing session on the same bench, the multimeter observed $V_{\text{multimeter, val}} \approx 226.00\text{ V AC RMS}$. Comparing the recorded ESP32 telemetry ($228.16\text{ V}$) against this non-synchronous multimeter observation yields:
     $$\text{Delta}_{V\text{, val}} = \frac{|228.16\text{ V} - 226.00\text{ V}|}{226.00\text{ V}} \times 100\% = \mathbf{0.96\%}$$
     *Academic Disclosure:* Because the multimeter and ESP32 readings in Session 2 were not captured synchronously by an automated data logger, this $0.96\%$ difference represents an observational cross-session comparison (reflecting nominal AC mains fluctuation between experimental runs) rather than an automated synchronous hardware validation.

4. **State Transition:** The calibration status transitions to `VOLTAGE_CALIBRATED`.

---

### 3.3 Stage 3: Current Sensing & Reference Appliance Validation

1. **Reference Appliance:** A physical **Walton WTF9M3 table/stand fan** (manufacturer nameplate rated active power $P_{\text{rated}} = 60\text{ W}$) is connected to Load 1.
2. **Multimeter Measurement:** With the fan operating in steady state on mains power, multimeter measurements record:

$$V_{\text{multimeter, val}} \approx \mathbf{226.00\text{ V AC RMS}}, \quad I_{\text{load, multimeter}} \approx \mathbf{0.28\text{ A AC RMS}}$$

3. **Deterministic Apparent Power:**

$$S_{\text{apparent, bench}} = V_{\text{multimeter, val}} \times I_{\text{load, multimeter}} = 226.00\text{ V} \times 0.28\text{ A} = \mathbf{63.28\text{ VA}}$$

4. **Power Factor & Quantization Disclosures:**
   - **Power Factor (Explicitly Unmeasured):** The Walton WTF9M3 nameplate specifies $60\text{ W}$ rated active power but does not specify an operating power factor. Operating power factor was not measured on the bench. The ratio $\frac{60\text{ W}}{63.28\text{ VA}} \approx 0.948$ is a theoretical comparison ratio between nameplate rated wattage and measured apparent power; it must not be interpreted as an experimental power factor measurement.
   - **Quantization:** For an ACS712-20A ($S_I = 0.100\text{ V/A}$) with the $10\text{k}\Omega / 15\text{k}\Omega$ voltage divider ($\alpha = 0.600$), the effective sensitivity at the ESP32 ADC pin is $60.0\text{ mV/A}$.
   - The 12-bit ADC quantization resolution is $\Delta I = \frac{3.30\text{ V} / 4095}{0.060\text{ V/A}} \approx 13.43\text{ mA/count}$.
   - At $I_{\text{RMS}} = 0.28\text{ A}$, the peak AC current swing is $I_{\text{peak}} \approx 0.28 \times \sqrt{2} \approx 0.396\text{ A}$, producing a peak ADC excursion of $\approx \pm 29.5\text{ counts}$ around the quiescent zero offset ($I_{\text{zero}} = 2537.18$).
   - This signal swing is well above the firmware software noise cutoff threshold ($I_{\text{cutoff}} = 0.050\text{ A} = 50\text{ mA}$), but the $\pm 30\text{ count}$ dynamic range across a 4096-count full scale confirms that sub-ampere residential appliances operate in the low-quantization region of a 20A Hall-effect sensor. This is explicitly disclosed as a hardware precision boundary.

---

## 4. Summary of Experimental Verification Gates

| Phase / Gate | Sensing Subsystem & Verification Criteria | Empirical Status | Evidence Source |
|---|---|---|---|
| **Phase 8.1: Zero Offsets** | Quiescent DC bias derived from physical 3000ms ADC burst | **PASSED [MEASURED]** | NVS Flash (`"hems_cal"`), Supabase Row #811 ($V_{\text{zero}} = 2539.65, I_{\text{zero}} = 2537.18$) |
| **Phase 8.2: Voltage Scale** | Voltage sensing calibrated to $225.00\text{ V}$ ref (residual offset $1.40\%$; cross-session delta $0.96\%$ vs ~226V obs) | **PASSED [EMPIRICALLY CALIBRATED; CROSS-SESSION COMPARISON RECORDED]** | $K_V = 0.619060$, $V_{\text{live}} = 228.16\text{ V}$, Supabase Row #836 |
| **Phase 8.3: Environmental** | DHT22 indoor temperature and relative humidity valid | **PASSED [MEASURED]** | $T = 32.5^{\circ}\text{C}$, $H = 83.4\%$, Supabase Row #811 |
| **Phase 8.4: Persistence** | All parameters survive reboot and restore from NVS flash | **PASSED [MEASURED]** | ESP32 Core 0 boot log, NVS namespace `"hems_cal"` |
| **Phase 8.5: Load Validation** | Physical reference load (Walton fan: $60\text{W}$ rated, $226\text{V}$, $0.28\text{A}$ measured, $S = 63.28\text{ VA}$) | **PASSED [PHYSICAL LOAD MEASURED / EMPIRICAL ACS712 & REAL POWER BENCHMARK PENDING]** | Bench multimeter reference readings, Section 3.3 |
