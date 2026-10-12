# Chapter 2: Literature Review & Thematic Synthesis

## 2.1 Introduction & Thematic Scope of the Literature Review

Residential energy management has evolved rapidly from static, timer-based appliance scheduling into intelligent, multi-layered Home Energy Management Systems (HEMS) integrating renewable generation, statistical load modeling, predictive optimization, and physical Internet of Things (IoT) actuation [P52], [P53], [P54]. Within modern decentralized smart grids, the residential sector represents both a significant proportion of aggregate electricity consumption and a primary source of stochastic demand variability [P57]. Concurrently, the increasing penetration of residential behind-the-meter Solar Photovoltaic (PV) installations has transformed households from passive consumers into active "prosumers" who generate, consume, and store electrical energy locally [P53], [P56]. 

However, realizing effective solar self-consumption in residential settings presents significant methodological and engineering challenges. Solar PV generation is inherently intermittent and subject to rapid meteorological fluctuations, while residential load demand is driven by volatile occupant behavioral dynamics [P54], [P58]. Conventional deterministic energy management approaches rely on point forecasts that neglect forecast uncertainty, often triggering unbudgeted peak-grid reliance, battery depletion, or unnecessary load curtailment when real-time conditions deviate from predictions [P26], [P31], [P32]. Furthermore, while complex machine learning models—such as Deep Reinforcement Learning (DRL) and Deep Neural Networks (DNNs)—have demonstrated strong empirical accuracy in academic simulations, their operational adoption remains constrained by high computational overhead, opaque "black-box" decision logic, and a widespread absence of physical embedded microcontroller implementation with verified phase-isolation safety interlocks [P01], [P08], [P42].

To systematically contextualize these challenges and establish the theoretical foundation of this thesis, this chapter conducts an evidence-based thematic review across a curated literature corpus of **58 peer-reviewed publications**, comprising:
1. **24 Primary Core Studies:** High-relevance empirical and algorithmic benchmarks across residential HEMS scheduling, solar and load forecasting, uncertainty quantification, explainable artificial intelligence (XAI), and embedded IoT testbeds (`P01–P03`, `P08`, `P14`, `P18–P20`, `P22`, `P25–P27`, `P29`, `P31`, `P32`, `P35`, `P36`, `P39`, `P41–P45`, `P47`, `P51`).
2. **10 Foundational Reviews & Surveys:** Comprehensive survey articles establishing domain taxonomies, field-wide classifications, and overarching architectural paradigms (`P50`, `P52–P58`, `R01`, `R02`).
3. **24 Supporting Technical Studies:** Targeted technical literature providing auxiliary baseline models, theoretical formulations, and contextual domain benchmarks (`P04–P07`, `P09–P13`, `P15–P17`, `P21`, `P23`, `P24`, `P28`, `P30`, `P33`, `P34`, `P37`, `P38`, `P40`, `P46`, `P48`, `P49`).

### Epistemic Grounding & Tripartite Evidence Boundary
To maintain absolute academic integrity, all analytical comparisons in this review are bounded strictly within the reviewed 58-paper corpus. Furthermore, this review enforces a strict tripartite separation across all evaluated literature:
- **A. Published Findings:** Algorithmic architectures, mathematical formulations, and reported characteristics documented in the source literature.
- **B. Author-Stated Limitations:** Constraints and boundary conditions explicitly acknowledged by the original authors.
- **C. Project Analytical Gaps:** Critical comparative evaluations identifying unresolved engineering requirements within the context of safe, explainable, and embedded residential solar-aware HEMS.

All literature entries are classified under **`DOI/Metadata Verified & Extraction Audited`** status, authenticated against persistent Crossref Digital Object Identifiers (DOIs) and audited structured extraction records in `Structured_Literature_Extraction_Table.xlsx`. Proposed system findings are explicitly demarcated as **`Project Experiment Results (Repository Artifacts Inspected)`**, derived directly from inspected repository source code (`firmware/config.h`) and stored machine learning benchmark JSON outputs (`ml/solar/results/comparison_table.json`, `ml/risk_module/coverage_experiments/k_selection.json`).

### Synthetic Dataset Evaluation Disclosure
In accordance with rigorous academic reporting standards, this thesis explicitly discloses that the empirical machine learning models developed in this work utilize a **synthetic cross-regional evaluation pairing**:
- **Residential Load Benchmark:** Individual household active power consumption timeseries from the benchmark UCI Machine Learning Repository dataset collected in **Sceaux, France (2006–2010)** [P20], [P36].
- **Solar Meteorological Data:** Forecast-oriented meteorological variables derived from historical/reanalysis archives provided by the Open-Meteo historical API for **Kaliakair, Bangladesh (2020–2026)**.

This pairing is employed as a decoupled cross-regional evaluation framework for assessing forecasting outputs and risk-aware transfer-switching logic under observed seasonal variation in the respective datasets, and is not presented as a single physically co-located or temporally matched microgrid measurement.

---

## 2.2 HEMS Architecture & Optimization Paradigms

Home Energy Management Systems serve as the central decision-making layer coordinating residential generation, battery energy storage systems (BESS), flexible appliance loads, and grid interactions [P52], [P53]. Within the reviewed literature corpus, optimization and decision-making frameworks generally fall into four primary paradigms: (1) classical mathematical programming, (2) Model Predictive Control, (3) Deep Reinforcement Learning, and (4) rule-based heuristic expert engines (summarized in **Table A**).

```
+----------------------------------------------------------------------------------------------------+
|                                  HEMS DECISION ENGINE PARADIGMS                                    |
+---------------------------------+----------------------------------+-------------------------------+
| Mathematical Optimization       | Deep Reinforcement Learning      | Rule-Based Risk Engine        |
| - MILP / MINLP Solvers          | - Actor-Critic / DDPG Agents     | - Closed-Form Safety Margins  |
| - Exact global optimality       | - Dynamic policy adaptation      | - Algebraic O(1) complexity   |
| - High computational overhead   | - High sample inefficiency       | - Real-time MCU feasibility   |
| - Desktop solver dependency     | - Black-box stability concerns   | - Deterministic execution     |
+---------------------------------+----------------------------------+-------------------------------+
```

### 2.2.1 Classical Mathematical Optimization (MILP & MINLP)
Mixed-Integer Linear Programming (MILP) and Mixed-Integer Non-Linear Programming (MINLP) formulations have long served as the theoretical standard for residential demand-side management [P03], [P31], [P52]. These methods construct rigorous algebraic cost functions—typically minimizing total electricity billing costs under Time-of-Use (ToU) or real-time pricing (RTP) tariffs, subject to operational constraints such as appliance task deadlines, minimum runtimes, battery state-of-charge (SoC) dynamics, and peak demand caps [P53].

While MILP formulations guarantee exact mathematical optimality within the modeled constraint space, they exhibit substantial practical drawbacks in real-time residential deployments:
- **Computational Complexity:** The combinatorial explosion of integer variables representing binary relay states ($x_{i,t} \in \{0, 1\}$) across multi-appliance, multi-hour horizons renders MINLP NP-hard [P52].
- **Solver Overhead:** Solving MILP models online requires commercial mathematical solvers (e.g., GAMS, CPLEX, Gurobi) or resource-intensive open-source solvers (e.g., CBC, GLPK) executing on desktop-class workstations, rendering direct execution on low-cost edge microcontrollers infeasible [P03], [P31].
- **Sensitivity to Forecast Deviations:** Open-loop MILP schedules calculated at day-ahead horizons suffer severe degradation when intra-hour solar irradiance drops or unexpected household load spikes occur, necessitating continuous re-solving [P31], [P32].

### 2.2.2 Model Predictive Control (MPC)
To mitigate the open-loop vulnerability of static MILP, closed-loop Model Predictive Control (MPC) implements a receding horizon framework [P03], [P32]. At each control time-step, MPC solves an optimization problem across a finite forward horizon (e.g., 24 hours), applies only the first control action, and repeats the optimization at the next step using updated system feedback (such as real-time smart meter power readings and refreshed solar forecasts) [P03]. 

Yuan et al. (2025) [`[P03]`] demonstrated a closed-loop MPC framework coupled with MILP, validating load-balancing performance on a specialized Typhoon HIL 402 real-time emulator coupled to a digital signal processor (DSP). While MPC significantly enhances disturbance rejection, its computational requirements remain demanding for low-cost microcontrollers, as it requires continuous online matrix inversions and quadratic/linear programming solver re-evaluations at every control interval [P03], [P32].

### 2.2.3 Deep Reinforcement Learning (DRL)
In response to the computational bottleneck of online mathematical solvers, model-free Deep Reinforcement Learning (DRL) has gained substantial attention [P01], [P58]. In a DRL formulation, an artificial agent interacts with a simulated Markov Decision Process (MDP) environment, learning an optimal mapping from observed states (weather, indoor temperature, battery SoC, grid tariff) to control actions (appliance switching, battery dispatch) via deep neural networks [P01].

Nejati Amiri et al. (2026) [`[P01]`] implemented a Deep Deterministic Policy Gradient (DDPG) actor-critic architecture to manage microgrid battery storage while incorporating a battery degradation penalty. Once offline training converges, online policy execution requires only a forward neural network pass, significantly reducing execution latency relative to online MILP solvers. Similarly, Huy et al. (2023) [`[P08]`] trained a supervised neural network surrogate on pre-computed offline MILP schedules, deploying the lightweight inference script onto an embedded Raspberry Pi 4 edge node.

Despite their low online computational cost, DRL approaches face critical adoption hurdles in residential environments:
1. **Sample Inefficiency & Convergence Instability:** Training deep Q-networks or actor-critic agents requires millions of interaction steps in simulation, making initial commissioning on physical residential hardware challenging [P01], [P58].
2. **Black-Box Opacity & Constraint Violations:** Neural network policies offer no formal mathematical guarantees against constraint violations. During out-of-distribution grid price spikes or sudden sensor dropouts, unconstrained DRL agents can output erratic relay switching actions that violate physical appliance interlocks or exceed household peak-power limits [P01], [P08].

### 2.2.4 Rule-Based Risk-Aware Decision Heuristics
Recognizing the limitations of complex optimization solvers and black-box DRL, deterministic rule-based heuristic engines have emerged as a practical alternative for consumer-grade IoT systems [P02], [P39], [P45]. Devanathan et al. (2025) [`[P02]`] proposed a greedy priority-based appliance scheduler driven by Long Short-Term Memory (LSTM) solar forecasts within a virtual web platform, demonstrating effective solar self-consumption without mathematical solver overhead.

However, existing rule-based literature frequently exhibits a critical vulnerability: **the absence of statistical uncertainty margins** [P02], [P45]. When rule engines operate on unhedged point forecasts ($\hat{P}_{	ext{solar}} - \hat{P}_{	ext{load}}$), any overestimation of solar generation or underestimation of baseline load causes immediate, unbudgeted grid import or nuisance tripping [P02]. 

This project resolves this fundamental limitation by establishing an **algebraic, risk-bounded decision engine** governed by an empirical safety margin ($S_{	ext{safe}}$):
$$S_{	ext{safe}}(t) = \hat{P}_{	ext{solar}}(t) - \hat{P}_{	ext{load}}(t) - k \cdot \sigma_{	ext{net}}(t)$$
where $\sigma_{	ext{net}}(t) = \sqrt{\sigma_{	ext{solar}}^2(t) + \sigma_{	ext{load}}^2(t)}$ represents the combined forecast standard error, and $k$ is a tunable risk tolerance coefficient. By computing this closed-form algebraic evaluation in $O(1)$ arithmetic complexity, the proposed decision engine achieves real-time deterministic execution on an ESP32 microcontroller without requiring online numerical solvers, while simultaneously recommending a 24-hour ahead optimal deferral window ($t^* = rg\max_t S_{	ext{safe}}(t)$) for heavy deferrable loads.

---

## 2.3 Residential Solar PV Generation Forecasting

Accurate forecasting of behind-the-meter residential solar PV generation is essential for proactive load shifting and battery dispatch [P18], [P19], [P54]. Within the literature corpus, solar forecasting methods span physical parametric modeling, statistical time series, and machine learning architectures (summarized in **Table B**).

### 2.3.1 Physical vs. Data-Driven Machine Learning Models
Physical PV models apply deterministic thermodynamic equations to estimate power output from plane-of-array irradiance, ambient temperature, panel surface orientation, and manufacturer efficiency curves [P14], [P18]. While physically interpretable, these models require precise on-site metadata (panel tilt, azimuth, temperature coefficients, inverter degradation), which are rarely accessible or perfectly calibrated in residential consumer installations [P14].

Data-driven machine learning models overcome this barrier by learning non-linear empirical mappings directly from historical weather data [P18], [P19], [P35]. Brester et al. (2023) [`[P18]`] evaluated Feedforward Neural Networks (FFNN) across three PV sites in Kuopio, Finland, demonstrating that data-driven architectures trained on operational Numerical Weather Prediction (NWP) forecasts achieve superior accuracy over purely physical benchmarks. Hossain et al. (2020) [`[P19]`] utilized an LSTM architecture for 1-hour ahead rooftop PV prediction in Malaysia, capturing intra-day temporal dependencies.

### 2.3.2 Non-Circular Feature Engineering vs. Target Data Leakage
A critical methodological vulnerability identified across several empirical solar forecasting studies is **target circularity and data leakage** [P18], [P35]. In physical PV systems, real-time power output ($P_{	ext{PV}}$) is directly proportional to simultaneous Global Tilted Irradiance ($	ext{GTI}$) reaching the panel surface ($P_{	ext{PV}} pprox \eta \cdot A \cdot 	ext{GTI}$). In simulation studies where historical ground-truth power is generated synthetically from measured irradiance, feeding concurrent solar irradiance ($I_{	ext{global}}$) as a predictive feature produces an artificially inflated coefficient of determination ($R^2 pprox 1.0000$), because the machine learning model merely learns to invert the underlying physical generation formula rather than forecasting weather-driven dynamics.

In real-world operational deployments, high-accuracy concurrent pyranometer ground measurements are not available in advance [P18]. To eliminate target circularity and establish an operationally deployable benchmark, this thesis strictly excludes direct irradiance variables from the predictive feature set. Instead, the proposed solar forecasting pipeline ingests forecast-oriented meteorological features derived from Open-Meteo historical/reanalysis archives (total cloud cover, 2-meter air temperature, relative humidity, and 10-meter wind speed). 

Evaluated across a strict chronological 80/20 train/test split ($N=11,612$ held-out test hours), the proposed Random Forest model achieves $R^2 = 0.9547$, $	ext{MAE} = 0.0641	ext{ kW}$, and $	ext{RMSE} = 0.1244	ext{ kW}$, outperforming physical baselines while maintaining complete operational non-circularity.

---

## 2.4 Residential Household Load Forecasting

Forecasting individual residential household load is widely recognized as substantially more challenging than aggregate substation or regional grid forecasting [P20], [P22], [P25], [P57]. While aggregate grid demand exhibits smooth, highly predictable diurnal curves driven by the Law of Large Numbers, individual household profiles are characterized by extreme volatility, high peak-to-average power ratios, and non-periodic spikes caused by sudden occupant appliance usage [P25], [P57].

### 2.4.1 Model Architectures & Feature Engineering Paradigms
The literature corpus reflects extensive exploration of tree-based ensembles, deep recurrent networks, and hybrid architectures for household load prediction (**Table B**). G R et al. (2025) [`[P20]`] evaluated a hybrid XGBoost-ANN architecture on the benchmark UCI electricity dataset, highlighting the predictive value of historical active power lags. Irankhah et al. (2024) [`[P22]`] proposed a Genetic Algorithm-optimized CNN-BiLSTM network for multi-horizon load forecasting in smart residential buildings.

Importantly, Forootani et al. (2022) [`[P25]`] conducted a systematic comparative benchmark across 50 smart-metered residential homes from the Irish Commission for Energy Regulation (CER) dataset, comparing CatBoost, XGBoost, Random Forest, and Multi-Layer Perceptrons. Their findings demonstrated that **carefully engineered tree-based gradient boosting models consistently match or outperform deep recurrent neural networks for single-household load forecasting**, while requiring orders of magnitude less training time and offering greater robustness against hyperparameter sensitivity.

### 2.4.2 Non-Leaky Autoregressive Lag Structures
A prevalent form of data leakage in published load forecasting benchmarks arises from the inclusion of contemporaneous electrical variables—such as same-hour sub-metering circuit currents ($I_{	ext{sub1}}, I_{	ext{sub2}}$) or instantaneous household current intensity ($I_{	ext{total}}$)—as model inputs [P20], [P36]. Because total active power is physically defined as $P = V \cdot I \cdot \cos(	heta)$, including same-hour current measurements reduces the forecasting task to trivial contemporaneous regression ($R^2 > 0.999$), obscuring true predictive capability.

To preserve strict methodological integrity, our load forecasting pipeline relies exclusively on historical autoregressive lag features ($P_{t-1}, P_{t-24}$) and cyclical temporal encodings ($\sin/\cos$ hour-of-day, day-of-week, month). Evaluated on the benchmark UCI dataset ($N=6,532$ held-out test hours), the Random Forest forecaster achieves $R^2 = 0.5929$, $	ext{MAE} = 0.3321	ext{ kW}$, and $	ext{RMSE} = 0.4838	ext{ kW}$. This represents a $+69.39\%$ relative improvement over the naive persistence baseline ($R^2 = 0.3500$), accurately characterizing the stochastic boundaries of individual residential predictability without invasive sub-metering.

---

## 2.5 Uncertainty Quantification & Risk-Aware Decision Systems

Because both solar generation and household load are inherently stochastic, deterministic point forecasts provide an incomplete basis for risk-critical energy management decisions [P26], [P27], [P31], [P54]. Incorporating statistical Uncertainty Quantification (UQ) is essential to protect residential systems against unexpected grid imports, demand charge violations, and equipment stress (**Table C**).

```
+----------------------------------------------------------------------------------------------------+
|                         UNCERTAINTY QUANTIFICATION (UQ) PARADIGMS IN HEMS                          |
+---------------------------------+----------------------------------+-------------------------------+
| Parametric & Scenario Trees     | Non-Parametric Quantile Methods  | Empirical Heteroskedastic     |
| - CVaR-constrained MILP [P31]   | - Quantile CNN-LSTM [P26]        |   Safety Margin (Our Work)    |
| - Stochastic MPC [P32]          | - Conformal Inference [P27]      | - Empirical k*sigma buffer    |
| - Exponential scenario scaling  | - Pinball loss quantile crossing | - Conditional error bucketing |
| - High solver complexity        | - Server-level GPU requirement   | - Algebraic O(1) edge gating  |
+---------------------------------+----------------------------------+-------------------------------+
```

### 2.5.1 Review of Existing UQ Formulations
1. **Quantile Regression & Pinball Loss:** Sesay et al. (2026) [`[P26]`] and Yang et al. (2024) [`[P29]`] implemented deep quantile regression neural networks optimizing pinball loss across specific percentiles ($q_{0.10}, q_{0.50}, q_{0.90}$). While flexible, standard quantile regression networks require large multi-output neural architectures and frequently suffer from *quantile crossing anomalies* (where lower quantiles mathematically exceed upper quantiles) unless constrained by auxiliary non-crossing penalty terms [P26].
2. **Conformal Prediction:** Suresh et al. (2026) [`[P27]`] explored non-parametric Adaptive Conformal Inference (ACI) to construct prediction intervals with finite-sample statistical coverage guarantees ($1-lpha$). Although conformal methods provide distribution-free marginal coverage, translating these dynamic scalar bounds into real-time multi-relay transfer-switching logic remains largely unaddressed in prior literature.
3. **Scenario Trees & CVaR Bounding:** Javadi et al. (2021) [`[P31]`] and van der Meer et al. (2021) [`[P32]`] applied Conditional Value-at-Risk (CVaR) and Stochastic MPC using discrete probability scenario trees. While CVaR provides rigorous mathematical bounding over worst-case tail losses, generating and solving scenario trees scales exponentially with horizon length, requiring heavy desktop optimization software (GAMS/CPLEX) that cannot run directly on low-cost consumer microcontrollers [P31], [P32].

### 2.5.2 The Proposed Empirical Heteroskedastic Safety Margin
To bridge the gap between statistical rigor and edge microcontroller feasibility, this thesis develops an **empirical residual safety margin with heteroskedastic conditional error bucketing**. 

Recognizing that solar forecast residual variance ($\sigma_{	ext{solar}}^2$) is strongly heteroskedastic—exhibiting substantially higher variance during partially cloudy conditions than during clear-sky noon hours—our framework partitions historical residuals into conditional meteorological buckets (stratified by cloud cover deciles for solar, and by hour-of-day for load). 

An empirical coverage calibration experiment across $k \in [0.0, 3.0]$ demonstrates that setting $k = 1.0$ achieves **$93.9\%$ empirical solar coverage, $88.4\%$ load coverage, and $81.5\%$ net solar self-consumption utilization** on held-out test data. This closed-form algebraic buffer enables robust, risk-aware relay gating without complex optimization solvers.

---

## 2.6 Explainable AI in Energy Management Systems

As machine learning models assume greater operational authority in residential energy systems, interpretability and explainability have become vital prerequisites for user trust, algorithmic accountability, and system debugging [P35], [P36], [P58] (summarized in **Table D**).

### 2.6.1 Attribution Methods (SHAP vs. LIME)
Post-hoc Explainable AI (XAI) techniques generally fall into perturbation-based local surrogates (such as LIME) and game-theoretic Shapley value frameworks (such as SHAP) [P35], [P36]. Devanathan et al. (2025) [`[P36]`] conducted a comparative explainability evaluation on the UCI load dataset using both TreeSHAP and LIME, showing that while LIME produces intuitive local approximations, its sampling-based perturbations can yield inconsistent feature rankings across adjacent runs. 

In contrast, Lundberg’s TreeSHAP algorithm guarantees foundational mathematical properties—namely efficiency, symmetry, dummy player invariance, and exact additivity [P35], [P36]:
$$\hat{f}(x) = E[f(x)] + \sum_{i=1}^{M} \phi_i(x)$$
Aduama et al. (2026) [`[P35]`] and Bhandary et al. (2024) [`[P41]`] applied TreeSHAP to ensemble solar and residential load models, utilizing beeswarm summary plots, force plots, and waterfall charts to visualize global feature importance and local instance attributions.

### 2.6.2 The Need for Decoupled Model-Level vs. System-Level XAI
A major gap identified across the reviewed literature corpus is the **conflation of model-level forecast attributions with system-level control causality** [P01], [P36], [P39]. In existing studies, XAI is typically applied in one of two suboptimal configurations:
1. **Model-Only Silo:** SHAP is applied purely to explain why a solar or load forecast is $\hat{P}	ext{ kW}$, providing no insight into why downstream relays switched or why an appliance was denied [P35], [P36], [P41].
2. **Coupled Black-Box Attribution:** SHAP is applied directly to deep reinforcement learning policy networks [P01], presenting raw, high-dimensional Shapley vectors to end-users who cannot intuitively deduce actionable conclusions.

To address this challenge, our architecture establishes a **strictly decoupled dual-layer XAI framework**:
- **Layer 1 (Model-Level XAI):** Computes exact TreeSHAP attributions ($\sum \phi_i = \hat{f}(x) - E[f(x)]$ verified to float precision) to explain *why the machine learning models predicted specific power values* based on underlying meteorological and lag features (e.g., *“Cloud cover $=75\%$ reduced solar forecast by $-0.21	ext{ kW}$”*).
- **Layer 2 (System-Level Causal XAI):** A deterministic rule-based natural language generation engine that explains *why the HEMS allowed or denied physical appliance activation* in terms of the risk-adjusted safety margin ($S_{	ext{safe}}$), net deficit, and recommended optimal deferral window ($t^*$) (e.g., *“Washing Machine activation denied: available safe solar surplus ($0.32	ext{ kW}$) is below device rating ($0.50	ext{ kW}$). Defer start to 13:00 ($t^*$) for peak solar coverage”*).

This intentional architectural separation is designed to prevent conflation between forecasting model drivers and downstream decision rationale.

---

## 2.7 Embedded Hardware Platforms & Real-Time IoT Implementation

Bridging the gap between theoretical simulation and physical realization requires deploying energy management logic onto embedded microcontroller hardware interfaced with electrical metrology sensors, safety interlocks, and actuation relays [P03], [P08], [P42] (summarized in **Table E**).

```
+----------------------------------------------------------------------------------------------------+
|                         EMBEDDED HARDWARE ARCHITECTURES IN LITERATURE                              |
+---------------------------------+----------------------------------+-------------------------------+
| Hardware-in-the-Loop (HIL)      | Single-Board Computers (SBC)     | Dual-Core Microcontroller     |
| - Typhoon HIL 402 + DSP [P03]   | - Raspberry Pi 4 Linux [P08,P51] |   ESP32 FreeRTOS (Our Work)   |
| - Industrial power electronic   | - High power consumption (3-7W)  | - Low power consumption (<1W) |
|   emulation environment         | - Linux OS non-deterministic     | - Deterministic FreeRTOS task |
| - High capital cost ($10k+)     |   real-time scheduling latency   |   pinning & 300ms dead-time   |
+---------------------------------+----------------------------------+-------------------------------+
```

### 2.7.1 Hardware Review Across Literature
1. **Hardware-in-the-Loop Emulation:** Yuan et al. (2025) [`[P03]`] deployed HEMS control logic onto a Texas Instruments DSP linked to a Typhoon HIL 402 emulator. While HIL provides high-fidelity electrical testing, the prohibitive equipment cost renders it inaccessible for consumer-scale mass deployments.
2. **Single-Board Computer Gateways:** Huy et al. (2023) [`[P08]`] and Rivkin et al. (2025) [`[P51]`] implemented HEMS controllers on Raspberry Pi single-board computers running Linux and Home Assistant. However, full operating systems incur higher quiescent power consumption ($3	ext{--}7	ext{ W}$), larger physical footprints, and non-deterministic kernel execution timing that can introduce variable jitter during high-frequency analog sampling.
3. **Microcontroller Implementations:** de Sousa et al. (2026) [`[P42]`], Pradhan et al. (2025) [`[P43]`], Singh et al. (2025) [`[P44]`], and Siregar et al. (2023) [`[P45]`] developed ESP32-based smart meters and IoT relays. These systems utilize modular sensors—such as the ADE7953 metrology IC via SPI [P42], PZEM-004T via UART [P43], [P45], or SCT-013 current transformers [P44]—to monitor consumption and transmit telemetry to cloud platforms (Firebase, Blynk, Docker backends).

### 2.7.2 Safety Interlocks & Dual-Core FreeRTOS Task Decoupling
Despite these advancements, prior microcontroller-based literature frequently exhibits two critical design vulnerabilities:
1. **Single-Threaded Blocking Loops:** In standard Arduino-style polling loops, blocking network routines (such as HTTP POST or WiFi reconnect sequences) freeze the main execution thread for several seconds, stalling local analog AC sampling and safety trip monitoring [P43], [P45].
2. **Absence of Break-Before-Make Transfer Interlocks:** When switching loads between grid mains and auxiliary solar inverter sources, simultaneous activation of opposing relays creates catastrophic short-circuits and cross-conduction between unsynchronized AC phases [P42], [P44].

To solve these physical deployment challenges, our prototype leverages a **Dual-Core FreeRTOS ESP32 DevKit** architecture with strict hardware and software decoupling:
- **Core 1 (Real-Time Sensing & Safety Control, Priority 2):** Dedicated exclusively to high-speed True-RMS analog voltage sampling via ZMPT101B ($K_V = 0.619060$, calibrated against bench multimeter standards) and current sensing via ACS712 on ADC1, executing within a deterministic **10 ms** control loop.
- **Core 0 (Asynchronous WiFi & HTTP Telemetry, Priority 1):** Dedicated to non-blocking JSON telemetry ingestion (`/ingest`, `/api/device/status`) over WiFi to a FastAPI backend and PostgreSQL database on a **5000 ms** cadence.
- **300 ms Software Break-Before-Make Dead-Time Interlock:** Firmware enforces a mandatory $300	ext{ ms}$ de-energization window when transferring any of the 4 appliance channels between the 4-Channel Grid Relay Bank (GPIO 16, 17, 18, 19) and the 4-Channel Solar Relay Bank (GPIO 21, 22, 23, 13), preventing phase cross-conduction.

---

## 2.8 Synthesis, Critical Research Gaps, and Thesis Motivation

The comprehensive thematic review conducted across this 58-paper literature corpus reveals that while individual sub-disciplines—such as machine learning forecasting, statistical uncertainty quantification, post-hoc explainability, and embedded IoT sensing—have achieved substantial maturity, **they remain largely fragmented in isolated technical silos** (**Table F**).

```
+----------------------------------------------------------------------------------------------------+
|                                CROSS-CUTTING SYNTHESIS & GAP MAPPING                               |
+----------------------------------------------------------------------------------------------------+
|  PREVAILING LITERATURE SILOS                    PROPOSED UNIFIED ARCHITECTURE                      |
|                                                                                                    |
|  [ Solar Forecasting ] (Often circular GTI) ──► [ Non-Circular Open-Meteo Pipeline ] (R2=0.9547)   |
|                                                                                                    |
|  [ Load Forecasting ]  (Leaky sub-metering) ──► [ Non-Leaky Lag Feature Engineering ] (R2=0.5929)  |
|                                                                                                    |
|  [ Uncertainty (UQ) ]  (Heavy scenario trees)──►[ Empirical Heteroskedastic Safety Margin (k*sigma)|
|                                                                                                    |
|  [ Explainability XAI] (Model-only attribution)─►[ Decoupled Dual-Layer XAI (TreeSHAP + Rule NL) ]  |
|                                                                                                    |
|  [ Physical Realization](Simulation / Blocking)─►[ Dual-Core FreeRTOS ESP32 + 300ms Dead-Time ]     |
+----------------------------------------------------------------------------------------------------+
```

### Summary of Identified Research Gaps (Within Reviewed Corpus)
1. **Gap 1 (Target Circularity in Solar Benchmarks):** Extensive reliance on contemporaneous solar irradiance inputs in academic models masks true operational forecasting error during weather transitions.
2. **Gap 2 (Unrealistic Data Leakage in Single-Home Load Forecasting):** Pervasive use of simultaneous current and sub-metering features in published load forecasting benchmarks obscures single-household predictability on benchmark datasets without intrusive sub-metering.
3. **Gap 3 (Computational Impracticality of Downstream UQ):** Advanced probabilistic and stochastic optimization methods (CVaR, SMPC, scenario trees) require commercial desktop solvers, rendering them unusable on low-cost residential IoT microcontrollers.
4. **Gap 4 (Explainability Conflation & Omission of Causal Decision Logic):** Existing energy XAI literature focuses almost exclusively on explaining model-level regression curves, leaving end-users without transparent, actionable explanations for why physical appliances were allowed, denied, or deferred.
5. **Gap 5 (Hardware Safety & Real-Time Task Coupling Deficits):** Published IoT prototypes lack rigorous FreeRTOS task pinning to decouple blocking telemetry from high-speed metrology, and fail to implement software-enforced break-before-make dead-time interlocks during source transfer switching.

### Research Motivation & Thesis Contributions
This thesis directly resolves these five systemic research gaps by designing, implementing, and validating an **end-to-end, explainable, risk-aware residential solar Home Energy Management System**. By integrating non-circular machine learning forecasting, empirical heteroskedastic safety buffers, decoupled dual-layer XAI, and dual-core FreeRTOS embedded hardware actuation, this work establishes a comprehensive, defensible, and practically deployable paradigm for residential solar-aware energy management.

---

## 2.9 Chapter Summary

This chapter has provided an evidence-based thematic review of residential HEMS architectures, solar and load forecasting methodologies, uncertainty quantification techniques, explainable AI frameworks, and embedded IoT hardware testbeds across a defined 58-paper literature corpus. The systematic gap analysis presented in **Table F** demonstrates the necessity for an integrated, lightweight, and explainable decision framework. The subsequent chapter (**Chapter 3: Methodology**) details the mathematical formulation, machine learning pipeline design, uncertainty calibration, and firmware engineering of the proposed Solar-Aware HEMS.
