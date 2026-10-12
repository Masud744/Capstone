# Literature Evidence Audit: Core Benchmarks & Systematic Reviews

This document catalogs the verified properties of the **24 Primary Core Studies** and **10 Foundational Reviews** comprising the principal synthesis corpus of the Solar-Aware HEMS research framework.

> **Corpus-Bounded Reporting Standard:** All analytical comparisons and limitation statements in this document reflect observations bounded strictly within this 58-paper reviewed corpus, grounded in DOI/Metadata Verified records and Structured Literature Extraction Records (not independently full-text verified).

---

## 1. Primary Core Synthesis Studies (24 Papers)

### [P01] Nejati Amiri, M. H. et al. (2026)
- **Citation:** Nejati Amiri, M. H. et al. (2026). Explainable deep reinforcement learning for resilient and battery-aware microgrid control. Energy Conversion and Management, 353, 121215. DOI: 10.1016/j.enconman.2026.121215
- **DOI:** ["Nejati Amiri]("Nejati Amiri)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Uninterpretable black-box RL policies for microgrid energy management and battery degradation control under renewable fluctuations.
- **Methodology:** Explainable Deep Reinforcement Learning (X-DRL) combining Deep Deterministic Policy Gradient (DDPG) with TreeSHAP and feature attribution for battery degradation-aware dispatch.
- **Data / Testbed:** Simulated residential microgrid load and solar PV generation data; 1-hour resolution over 1-year horizon; synthetic degradation profiles.
- **Hardware Platform:** Simulation/software only (Python/Gym microgrid simulation environment)
- **Audited Extraction-Field Scope / Limitation:** High computational complexity during SHAP value calculation for continuous high-dimensional action spaces; linear battery degradation assumptions.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Lacks physical ESP32 telemetry integration and does not perform real-time local load-shifting for discrete household appliances.
- **Relevance to HEMS Architecture:** Module 3 (Battery-Aware Dispatch & Degradation Modeling) and Module 4 (SHAP Explainability for Scheduling Actions).

### [P02] Devanathan, B. et al. (2025)
- **Citation:** Devanathan, B. et al. (2025). A Cloud-Integrated Virtual Framework for LSTM-Driven Solar Forecasting and Residential Energy Management. IEEE Access, 13, 135890-135905. DOI: 10.1109/access.2025.3601722
- **DOI:** ["Devanathan]("Devanathan)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Fragmented cloud-edge architectures and forecast inaccuracy for household rooftop PV integration and appliance scheduling.
- **Methodology:** Long Short-Term Memory (LSTM) neural networks trained on historical solar data, ingesting Open-Meteo weather API data, coupled with a priority-based greedy appliance scheduling algorithm deployed via an interactive web interface.
- **Data / Testbed:** Rooftop PV sensor data and smart meter load data from residential buildings in Chennai, India; 15-minute resolution; 12 months (2023–2024).
- **Hardware Platform:** Simulation/software only (Sensor-free virtual web platform using Open-Meteo API; no physical hardware prototype)
- **Audited Extraction-Field Scope / Limitation:** Future work stated by the authors includes multi-day forecasting and real-time energy optimization; the current study focuses on next-day forecasting.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, [Project Analytical Gap] Evaluated purely as a virtual/sensor-free simulation using deterministic point predictions and greedy heuristic dispatch; lacks formal uncertainty quantification (Quantile/CVaR), post-hoc XAI explainability, and physical edge microcontroller telemetry.
- **Relevance to HEMS Architecture:** Module 1 (Solar & Load Data Ingestion) and Module 3 (Appliance Scheduling Benchmark).

### [P03] Yuan, X. et al. (2025)
- **Citation:** Yuan, X. et al. (2025). Smart meter-driven home energy management using closed-loop optimization: Real-time simulation with Typhoon hard-in-loop. Journal of Building Engineering, 112, 113767. DOI: 10.1016/j.jobe.2025.113767
- **DOI:** ["Yuan]("Yuan)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Discrepancy between theoretical open-loop mathematical optimization and real-time physical power fluctuations in residential smart meters.
- **Methodology:** Closed-loop Model Predictive Control (MPC) and Mixed-Integer Linear Programming (MILP) driven by real-time smart meter feedback.
- **Data / Testbed:** High-resolution 1-second to 1-minute smart meter power datasets from residential households in Jiangsu, China; 6 months duration.
- **Hardware Platform:** HIL / Typhoon HIL emulator (Typhoon HIL 402 real-time hardware-in-the-loop power grid simulator connected to DSP controller)
- **Audited Extraction-Field Scope / Limitation:** Typhoon HIL setup requires specialized industrial simulation hardware not directly deployable on low-cost consumer microcontrollers.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Does not provide edge-native C++ firmware for consumer ESP32 boards; lacks XAI explainability for end-users.
- **Relevance to HEMS Architecture:** Module 3 (Closed-Loop Rolling Optimization) and Module 5 (Hardware Validation Paradigms).

### [P08] Huy, T. H. B. et al. (2023)
- **Citation:** Huy, T. H. B. et al. (2023). Real-time energy scheduling for home energy management system with energy storage system and electric vehicle based on supervised-learning strategy. Energy Conversion and Management, 292, 117340. DOI: 10.1016/j.enconman.2023.117340
- **DOI:** ["Huy]("Huy)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** High computational overhead of solving online non-linear mathematical optimization models in real-time embedded HEMS controllers.
- **Methodology:** Supervised Learning Approximation: Offline global MILP optimization generates thousands of optimal schedules used to train an Artificial Neural Network (ANN) for lightweight online edge inference.
- **Data / Testbed:** Residential electricity load profiles and rooftop PV generation data from Korea Electric Power Corporation (KEPCO); 15-minute resolution; 1 year.
- **Hardware Platform:** Real physical hardware prototype (Embedded Raspberry Pi 4 controller acting as local HEMS edge decision node)
- **Audited Extraction-Field Scope / Limitation:** Supervised neural network may generate sub-optimal or constraint-violating actions when encountering extreme out-of-distribution grid prices.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Does not quantify forecast uncertainty or provide CVaR risk buffers; lacks SHAP explainability.
- **Relevance to HEMS Architecture:** Module 3 (Fast Edge-Based Optimization Approximation) and Module 5 (Embedded Deployment).

### [P18] Brester, C. et al. (2023)
- **Citation:** Brester, C. et al. (2023). Evaluating neural network models in site-specific solar PV forecasting using numerical weather prediction data and weather observations. Renewable Energy, 207, 267-279. DOI: 10.1016/j.renene.2023.02.130
- **DOI:** ["Brester]("Brester)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Discrepancy between coarse NWP grid forecasts and microclimate rooftop solar irradiance at specific residential sites.
- **Methodology:** Multi-layer Perceptron (MLP), LSTM, and GBDT models integrating Numerical Weather Prediction (NWP) parameters (GHI, DNI, cloud cover, 2m temp) with local sensor logs.
- **Data / Testbed:** Site-specific solar PV installations across Finland; 1-hour resolution; 2 years of NWP model data (ECMWF & FMI) and on-site pyranometer logs.
- **Hardware Platform:** Simulation/software only (Python Scikit-Learn/Keras)
- **Audited Extraction-Field Scope / Limitation:** Relies on external commercial NWP feeds which can have severe latency or licensing costs.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Lacks quantile uncertainty intervals (QR/CVaR); does not integrate with smart home relay scheduling.
- **Relevance to HEMS Architecture:** Module 1 (Open-Meteo / NWP Weather Feature Integration) and Module 2 (Solar Regression).

### [P19] Hossain, M. S. et al. (2020)
- **Citation:** Hossain, M. S. et al. (2020). Short-Term Photovoltaic Power Forecasting Using an LSTM Neural Network and Synthetic Weather Forecast. IEEE Access, 8, 172524-172535. DOI: 10.1109/access.2020.3024901
- **DOI:** ["Hossain]("Hossain)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Solar PV forecast degradation when on-site real-time NWP data is missing or intermittently unavailable.
- **Methodology:** Long Short-Term Memory (LSTM) network combined with synthetic weather generation and statistical correlation mapping.
- **Data / Testbed:** Rooftop solar PV monitoring dataset from University of Malaya, Kuala Lumpur, Malaysia; 1-hour resolution; 1 full year.
- **Hardware Platform:** Simulation/software only (MATLAB Deep Learning Toolbox)
- **Audited Extraction-Field Scope / Limitation:** Synthetic weather cannot capture abrupt cloud transients or sudden monsoon thunderstorm events.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Older foundational LSTM architecture without probabilistic bounds or SHAP explainability.
- **Relevance to HEMS Architecture:** Module 2 (Foundational LSTM Baseline Architecture & Metric Benchmark).

### [P20] G R, H. et al. (2025)
- **Citation:** G R, H. et al. (2025). Advanced short-term load forecasting for residential demand response: An XGBoost-ANN ensemble approach. Electric Power Systems Research, 242, 111476. DOI: 10.1016/j.epsr.2025.111476
- **DOI:** ["G R]("G R)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** High non-linear volatility of individual household electrical load profiles causing poor demand response scheduling.
- **Methodology:** Heterogeneous ensemble combining eXtreme Gradient Boosting (XGBoost) and Artificial Neural Networks (ANN) with Bayesian hyperparameter optimization.
- **Data / Testbed:** Individual household smart meter dataset (UCI Machine Learning Repository - Individual Household Electric Power Consumption); 1-minute aggregated to 15-minute resolution; 4 years (2006–2010).
- **Hardware Platform:** Simulation/software only (Python/Scikit-Learn/XGBoost)
- **Audited Extraction-Field Scope / Limitation:** Point forecasts do not quantify extreme peak demand risk or uncertainty margins.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, No quantile loss formulation; no physical ESP32 edge deployment for real-time load control.
- **Relevance to HEMS Architecture:** Module 1 (UCI Dataset Preprocessing) and Module 2 (XGBoost Load Forecasting Benchmark).

### [P22] Irankhah, A. et al. (2024)
- **Citation:** Irankhah, A. et al. (2024). Optimized short-term load forecasting in residential buildings based on deep learning methods for different time horizons. Journal of Building Engineering, 84, 108505. DOI: 10.1016/j.jobe.2024.108505
- **DOI:** ["Irankhah]("Irankhah)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Multi-horizon (1-hour, 24-hour, 1-week) load forecasting accuracy degradation in residential buildings due to stochastic occupant behaviors.
- **Methodology:** Convolutional Neural Network integrated with Bidirectional Long Short-Term Memory (CNN-BiLSTM) optimized via Genetic Algorithm.
- **Data / Testbed:** Residential smart building dataset from Montreal, Canada; 15-minute resolution; 2 full years.
- **Hardware Platform:** Simulation/software only (Python TensorFlow/Keras)
- **Audited Extraction-Field Scope / Limitation:** High model parameter count resulting in long inference latency unsuitable for resource-constrained MCUs.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, No uncertainty quantification; lacks explainability on which weather/occupancy features drove load spikes.
- **Relevance to HEMS Architecture:** Module 2 (Multi-Horizon Deep Load Forecasting Model Comparison).

### [P25] Forootani, A. et al. (2022)
- **Citation:** Forootani, A. et al. (2022). Short-term individual residential load forecasting using an enhanced machine learning-based approach based on a feature engineering framework: A comparative study with deep learning methods. Electric Power Systems Research, 210, 108119. DOI: 10.1016/j.epsr.2022.108119
- **DOI:** ["Forootani]("Forootani)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Suboptimal feature selection in individual residential smart meter forecasting leading to overfitting on small datasets.
- **Methodology:** Comprehensive Feature Engineering Framework (lag features, cyclical temporal transforms, rolling statistics) combined with CatBoost and ExtraTrees.
- **Data / Testbed:** Smart meter readings from 50 households in Ireland (CER Smart Metering Project); 30-minute resolution; 1.5 years.
- **Hardware Platform:** Simulation/software only (Python Scikit-Learn/CatBoost)
- **Audited Extraction-Field Scope / Limitation:** Point-forecast only; does not provide confidence intervals for risk-aware scheduling.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, No downstream HEMS optimization or hardware relay actuation.
- **Relevance to HEMS Architecture:** Module 1 (Temporal Feature Engineering) and Module 2 (Gradient Boosted Load Models).

### [P26] Sesay, M. M. et al. (2026)
- **Citation:** Sesay, M. M. et al. (2026). Beyond point forecasting: Quantile CNN-LSTM load forecasting with uncertainty-aware battery scheduling for residential energy management. International Journal of Electrical Power & Energy Systems, 181, 112076. DOI: 10.1016/j.ijepes.2026.112076
- **DOI:** ["Sesay]("Sesay)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Deterministic point load forecasting ignores peak demand tail risk, causing battery depletion during high-tariff periods.
- **Methodology:** Quantile Convolutional LSTM (Q-CNN-LSTM) generating pinball-loss prediction intervals ($10\%, 50\%, 90\%$) coupled with a risk-constrained MILP battery scheduler.
- **Data / Testbed:** Pecan Street Dataport residential power data (Austin, Texas); 15-minute resolution; 2 full years (2021–2022).
- **Hardware Platform:** Simulation/software only (MATLAB/Simulink + Python optimization)
- **Audited Extraction-Field Scope / Limitation:** Pinball loss optimization can occasionally suffer quantile crossing if non-crossing penalty terms are omitted.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Lacks SHAP explainability for why specific quantiles shift; no physical ESP32 meter deployment.
- **Relevance to HEMS Architecture:** Module 2 (Quantile Regression Formulation) and Module 3 (Uncertainty-Aware Battery Scheduling).

### [P27] Suresh, V., Revathi, A. & Guerrero, J. M. (2026)
- **Citation:** Suresh, V., Revathi, A. & Guerrero, J. M. (2026). A non-parametric adaptive conformal inference based probabilistic hour-ahead solar PV power forecasting method. Scientific Reports, 16, 11730. DOI: 10.1038/s41598-026-40911-x
- **DOI:** ["Suresh]("Suresh)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Parametric Gaussian prediction intervals fail under non-Gaussian, asymmetric solar PV forecast error distributions.
- **Methodology:** Non-Parametric Adaptive Conformal Inference (ACI) applied on top of an XGBoost-LSTM hybrid model to guarantee finite-sample statistical coverage ($95\%$ confidence).
- **Data / Testbed:** Experimental rooftop solar installation at Aalborg University, Denmark; 1-minute to 1-hour resolution; 1 year.
- **Hardware Platform:** Simulation/software only (Python/Scikit-Learn/PyTorch)
- **Audited Extraction-Field Scope / Limitation:** Conformal interval widths expand drastically during highly volatile cloudy days, reducing dispatch efficiency.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Does not feed conformal bounds into a mathematical CVaR optimization solver; no IoT microcontroller hardware.
- **Relevance to HEMS Architecture:** Module 2 (Conformal Uncertainty Quantification & Statistical Validity Guarantees).

### [P29] Yang, Y. et al. (2024)
- **Citation:** Yang, Y. et al. (2024). A novel combined probabilistic load forecasting system integrating hybrid quantile regression and knee improved multi-objective optimization strategy. Applied Energy, 356, 122341. DOI: 10.1016/j.apenergy.2023.122341
- **DOI:** ["Yang]("Yang)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Single quantile models fail to capture joint tail uncertainties across complex industrial and residential load profiles.
- **Methodology:** Hybrid Quantile Regression Gradient Boosting (QR-GBDT) combined with Multi-Objective Knee-Point Optimization to minimize pinball loss and interval width simultaneously.
- **Data / Testbed:** Public smart meter datasets from ISO New England and Australian National Electricity Market; 30-minute resolution; 2 years.
- **Hardware Platform:** Simulation/software only (Python/C++ optimization framework)
- **Audited Extraction-Field Scope / Limitation:** Computationally demanding multi-objective Pareto optimization that cannot run on edge devices.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Lacks direct integration with residential HEMS appliance dispatch and lacks SHAP attribution.
- **Relevance to HEMS Architecture:** Module 2 (Quantile Pinball Loss & Interval Sharpness Optimization).

### [P31] Javadi, M. S. et al. (2021)
- **Citation:** Javadi, M. S. et al. (2021). Conditional value-at-risk model for smart home energy management systems. e-Prime - Advances in Electrical Engineering, Electronics and Energy, 1, 100006. DOI: 10.1016/j.prime.2021.100006
- **DOI:** ["Javadi]("Javadi)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Traditional expected-cost HEMS optimization exposes homeowners to catastrophic electricity bill spikes under extreme dynamic pricing events.
- **Methodology:** Conditional Value-at-Risk (CVaR) risk-aware Mixed-Integer Linear Programming (MILP) balancing expected operational cost against tail financial risk (95th percentile risk metric $\alpha, \beta$).
- **Data / Testbed:** Synthetic and historical residential household load and dynamic real-time market pricing traces from Nord Pool; 1-hour resolution; 1 year.
- **Hardware Platform:** Simulation/software only (GAMS / CPLEX mathematical solver)
- **Audited Extraction-Field Scope / Limitation:** Assumes known discrete probability scenario trees; does not generate real-time machine learning forecasts.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, No machine learning forecasting module (uses static scenarios); no XAI explainability or physical ESP32 deployment.
- **Relevance to HEMS Architecture:** Module 3 (Core Theoretical & Mathematical Formulation of CVaR Risk-Aware Scheduling).

### [P32] van der Meer, D. et al. (2021)
- **Citation:** van der Meer, D. et al. (2021). An alternative optimal strategy for stochastic model predictive control of a residential battery energy management system with solar photovoltaic. Applied Energy, 283, 116289. DOI: 10.1016/j.apenergy.2020.116289
- **DOI:** ["van der Meer]("van der Meer)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Stochastic PV and load forecast errors cause state-of-charge (SoC) constraint violations in residential battery storage systems.
- **Methodology:** Stochastic Model Predictive Control (SMPC) incorporating scenario generation from probabilistic density forecasts and chance-constrained battery bounds.
- **Data / Testbed:** Empirical rooftop solar PV generation and household load data from Uppsala University test houses, Sweden; 15-minute resolution; 1 full year.
- **Hardware Platform:** Simulation/software only (MATLAB/YALMIP optimization suite)
- **Audited Extraction-Field Scope / Limitation:** Scenario tree size scales exponentially with prediction horizon, causing high computational latency.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Lacks SHAP explainability for homeowner interface; does not run on low-cost embedded hardware.
- **Relevance to HEMS Architecture:** Module 3 (Rolling Stochastic MPC & Battery SoC Buffer Design).

### [P35] Aduama, P. et al. (2026)
- **Citation:** Aduama, P. et al. (2026). Explainable optimized voting ensemble for photovoltaic power forecasting. Energy and AI, 24, 100690. DOI: 10.1016/j.egyai.2026.100690
- **DOI:** ["Aduama]("Aduama)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Lack of transparency in black-box ensemble models combining disparate machine learning algorithms for solar power prediction.
- **Methodology:** Optimized Voting Ensemble (combining CatBoost, XGBoost, LightGBM, and ExtraTrees) with KernelSHAP and TreeSHAP global and local attribution.
- **Data / Testbed:** Solar PV power and meteorological sensor logs from 3 PV test stations in Ghana and USA (NREL); 15-minute resolution; 1 year.
- **Hardware Platform:** Simulation/software only (Python Scikit-Learn/SHAP)
- **Audited Extraction-Field Scope / Limitation:** KernelSHAP calculation for non-tree models is computationally slow for high-frequency streaming data.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, No quantile prediction intervals; no closed-loop HEMS appliance dispatch.
- **Relevance to HEMS Architecture:** Module 4 (SHAP Summary, Waterfall, and Interaction Visualizations for Solar Models).

### [P36] Devanathan, B. et al. (2025)
- **Citation:** Devanathan, B. et al. (2025). Explainable AI Framework Using XGBoost With SHAP and LIME for Multi-Scale Household Energy Forecasting. IEEE Access, 13, 142100-142118. DOI: 10.1109/access.2025.3602673
- **DOI:** ["Devanathan]("Devanathan)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Homeowners distrust automated smart energy forecasts and recommendations when underlying AI models operate as black boxes.
- **Methodology:** XGBoost and LightGBM multi-scale load forecasting combined with dual explainability: TreeSHAP (global feature importance) and LIME (local instance explanations).
- **Data / Testbed:** UCI Individual Household Electric Power Consumption dataset and Pecan Street smart meter data; 1-minute, 15-minute, and 1-hour resolutions; 4 years.
- **Hardware Platform:** Simulation/software only (Python/Scikit-Learn/SHAP/LIME)
- **Audited Extraction-Field Scope / Limitation:** Discrepancies between LIME and SHAP local feature rankings can cause user confusion; point forecasting only.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Does not provide uncertainty quantification (Quantile/Conformal); lacks real-time ESP32 relay actuation.
- **Relevance to HEMS Architecture:** Module 1 (UCI Dataset Benchmark), Module 2 (XGBoost Load Model), Module 4 (SHAP + LIME Explainability).

### [P39] Teixeira, B. et al. (2025)
- **Citation:** Teixeira, B. et al. (2025). Explainable AI framework for reliable and transparent automated energy management in buildings. Energy and Buildings, 347, 116246. DOI: 10.1016/j.enbuild.2025.116246
- **DOI:** ["Teixeira]("Teixeira)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Lack of operational trust and auditability in automated HVAC and appliance load-shedding control systems.
- **Methodology:** Explainable automated dispatch pipeline combining LightGBM energy forecasters with TreeSHAP explanations translated into rule-based textual rationales.
- **Data / Testbed:** Commercial and residential building smart sensor network in Porto, Portugal; 15-minute resolution; 1 year.
- **Hardware Platform:** Other hardware (Building automation gateway interfacing with Modbus energy meters)
- **Audited Extraction-Field Scope / Limitation:** Rule-generation logic relies on hardcoded threshold templates rather than dynamic generative AI.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Lacks mathematical CVaR risk optimization under solar forecast uncertainty; no ESP32 C++ firmware.
- **Relevance to HEMS Architecture:** Module 4 (XAI Rule Translation) and Module 6 (Natural Language Explanation Generation).

### [P41] Bhandary, A. et al. (2024)
- **Citation:** Bhandary, A. et al. (2024). Enhancing Household Energy Consumption Predictions Through Explainable AI Frameworks. IEEE Access, 12, 45120-45135. DOI: 10.1109/ACCESS.2024.3373552
- **DOI:** ["Bhandary]("Bhandary)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Uninterpretable black-box gradient boosting models predicting household peak power demands during demand response events.
- **Methodology:** CatBoost and Random Forest load regression augmented with SHAP TreeExplainer to quantify the exact marginal contribution of temperature, humidity, and calendar lags.
- **Data / Testbed:** Individual household electric power consumption logs from smart meters in Karnataka, India; 15-minute resolution; 12 months.
- **Hardware Platform:** Simulation/software only (Python/Scikit-Learn/SHAP)
- **Audited Extraction-Field Scope / Limitation:** Does not provide probabilistic confidence intervals; no physical relay hardware actuation.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, No uncertainty quantification; lacks closed-loop HEMS optimization.
- **Relevance to HEMS Architecture:** Module 4 (SHAP Beeswarm & Local Force Plot Generation for Residential Load).

### [P42] de Sousa, E. L. et al. (2026)
- **Citation:** de Sousa, E. L. et al. (2026). ESP32-S3-based single-phase smart meter with containerized IoT backend and residential consumption forecasting. Annals of Telecommunications, 1-18. DOI: 10.1007/s12243-026-01199-0
- **DOI:** ["de Sousa]("de Sousa)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Commercial smart meters are closed proprietary systems lacking open APIs, edge forecasting, and containerized backend integration.
- **Methodology:** Open-source smart meter architecture built around ESP32-S3 microcontroller, ADE7953 high-precision metering IC, MQTT/HTTP telemetry, and Dockerized edge backend with lightweight forecasting.
- **Data / Testbed:** Laboratory and residential testbed power measurements; 1-second sampling aggregated to 1-minute and 15-minute logs; 6 months field trial.
- **Hardware Platform:** ESP32 prototype (Custom PCB with ESP32-S3 MCU, ADE7953 metrology chip, current transformers, and isolated relays)
- **Audited Extraction-Field Scope / Limitation:** On-chip ESP32 forecasting is restricted to simple autoregressive models due to SRAM memory limits (512KB).
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Does not implement mathematical optimization (MILP/CVaR) or SHAP explainability on the microcontroller.
- **Relevance to HEMS Architecture:** Module 5 (ESP32-S3 Firmware Architecture, Metrology Calibration, and Edge Telemetry Pipeline).

### [P43] Pradhan, D. P. et al. (2025)
- **Citation:** Pradhan, D. P. et al. (2025). IoT-Based Smart Energy Monitoring System with Using ESP32 and PZEM-004T. 2025 IEEE International Conference on Communication, Computing and Information Sciences (CCPIS), 1-6. DOI: 10.1109/ccpis65231.2025.11233978
- **DOI:** ["Pradhan]("Pradhan)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** High cost and complex wiring of commercial AC power meters for home energy auditing and load tracking.
- **Methodology:** Low-cost smart metering node integrating ESP32 microcontroller with PZEM-004T AC digital power sensor over UART, transmitting Voltage, Current, Active Power, and Energy to Firebase / Cloud dashboard.
- **Data / Testbed:** Physical laboratory test bench with domestic resistive/inductive loads (bulbs, fans, heaters); real-time continuous 1-second logging.
- **Hardware Platform:** ESP32 prototype (ESP32 NodeMCU + PZEM-004T v3.0 TTL UART sensor + OLED display + 2-channel relay module)
- **Audited Extraction-Field Scope / Limitation:** No onboard predictive modeling or mathematical appliance scheduling algorithms.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Purely a telemetry monitoring node; lacks forecasting, risk optimization, and XAI layers.
- **Relevance to HEMS Architecture:** Module 5 (Direct Hardware Reference: ESP32 + PZEM-004T Sensor Circuit & UART Calibration).

### [P44] Singh, S. et al. (2025)
- **Citation:** Singh, S. et al. (2025). IoT-Based Smart Energy Meter with Theft Detection Using ESP32. 2025 IEEE International Conference on Information Technology, Electronics and Mobile Communication (IEMECON), 1-7. DOI: 10.1109/iemecon69302.2025.11365845
- **DOI:** ["Singh]("Singh)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Unauthorized power tapping and manual meter tampering in residential distribution circuits.
- **Methodology:** Differential current sensing using dual Current Transformers (CT) connected to ESP32 ADC, with automatic relay disconnect and SMS/MQTT alerts upon current imbalance.
- **Data / Testbed:** Experimental hardware setup with calibrated resistive loads and simulated shunt fault circuits; 1-second sampling.
- **Hardware Platform:** ESP32 prototype (ESP32 MCU + dual SCT-013 current sensors + 30A electromagnetic disconnect relay)
- **Audited Extraction-Field Scope / Limitation:** Relies on simple fixed threshold logic without adaptive learning for noisy appliance startup transients.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Does not perform solar PV integration or cost-optimized appliance scheduling.
- **Relevance to HEMS Architecture:** Module 5 (ESP32 ADC Metrology, CT Sensor Interfacing, and Safety Disconnect Relays).

### [P45] Siregar, Y. et al. (2023)
- **Citation:** Siregar, Y. et al. (2023). Smart Energy Meter Design with Notifications and Over-Electric Energy Consumption Cut-off with ESP32 MCU Node Using the Blynk IOT Application. 2023 International Conference on Electrical, Telecommunication and Computer Engineering (ELTICOM), 1-6. DOI: 10.1109/elticom61905.2023.10443168
- **DOI:** ["Siregar]("Siregar)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Uncontrolled household energy waste and risk of circuit overload beyond subscribed utility power limits.
- **Methodology:** ESP32-driven IoT smart cutoff meter interfacing with PZEM-004T sensor and Blynk IoT cloud platform for remote power capping and overload trip.
- **Data / Testbed:** Experimental testbed in residential installation in Medan, Indonesia; 5-second telemetry sampling; multi-week monitoring.
- **Hardware Platform:** ESP32 prototype (ESP32 DevKit + PZEM-004T power sensor + 1-channel 10A power relay + Blynk IoT App)
- **Audited Extraction-Field Scope / Limitation:** Relies on proprietary Blynk cloud; does not perform predictive load shifting or battery optimization.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, No predictive forecasting models or risk-aware mathematical scheduling.
- **Relevance to HEMS Architecture:** Module 5 (ESP32 Hardware Circuit, PZEM-004T Communication, and Relay Cut-off Safety).

### [P47] Franco, P. et al. (2021)
- **Citation:** Franco, P. et al. (2021). IoT Based Approach for Load Monitoring and Activity Recognition in Smart Homes. IEEE Access, 9, 45325-45339. DOI: 10.1109/access.2021.3067029
- **DOI:** ["Franco]("Franco)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Correlating low-level smart plug power measurements with human occupant activities for context-aware energy management.
- **Methodology:** Wireless smart plug sensor network utilizing ZigBee/WiFi gateways and Random Forest / Hidden Markov Models for user activity recognition.
- **Data / Testbed:** Real smart home testbed with 12 instrumented electrical appliances (smart plugs); 1-second power logs; 2 months.
- **Hardware Platform:** Real physical hardware prototype (Commercial smart plugs with ZigBee/WiFi telemetry and centralized coordinator gateway)
- **Audited Extraction-Field Scope / Limitation:** High deployment cost when instrumenting dozens of individual appliance sockets with dedicated smart plugs.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Lacks solar PV forecasting and mathematical CVaR optimization; no SHAP explainability.
- **Relevance to HEMS Architecture:** Module 1 (Appliance Behavior Characterization) and Module 5 (Smart Plug Telemetry Architecture).

### [P51] Rivkin, D. et al. (2025)
- **Citation:** Rivkin, D. et al. (2025). AIoT Smart Home via Autonomous LLM Agents. IEEE Internet of Things Journal, 12, 18450-18465. DOI: 10.1109/jiot.2024.3471904
- **DOI:** ["Rivkin]("Rivkin)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Problem Addressed:** Static automation scripts in smart homes fail to adapt to complex multi-room user requests and unforeseen device failures.
- **Methodology:** Multi-agent autonomous framework where specialized LLM agents (Planner Agent, Device Agent, Safety Verifier Agent) coordinate via Home Assistant API.
- **Data / Testbed:** Physical smart apartment testbed with 25 connected IoT devices (smart bulbs, smart plugs, AC units); 30 days continuous operation.
- **Hardware Platform:** Real physical hardware prototype (Home Assistant gateway on Raspberry Pi interfacing with commercial ZigBee/Matter IoT smart plugs and switches)
- **Audited Extraction-Field Scope / Limitation:** High token consumption and occasional action latency during multi-turn agent debate loops.
- **Corpus-Bounded Analytical Observation:** Within this reviewed corpus, Does not perform quantitative solar PV forecasting, quantile regression, or mathematical MILP/CVaR optimization.
- **Relevance to HEMS Architecture:** Module 6 (Multi-Agent LLM Orchestration, Safety Guardrails, and Home Assistant Integration).

---

## 2. Foundational Reviews & Systematic Surveys (10 Papers)

### [P14] Verdone, A. & Panella, M. (2025)
- **Citation:** Verdone, A. & Panella, M. (2025). A review of solar and wind energy forecasting: From single-site to multi-site paradigm. Applied Energy, 392, 126016. DOI: 10.1016/j.apenergy.2025.126016
- **DOI:** ["Verdone]("Verdone)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Review Scope:** Comprehensive review of methodological evolution and taxonomy from single-site time-series forecasting to spatio-temporal deep learning and probabilistic paradigms.
- **Taxonomic Framework:** Systematic literature survey and meta-analysis of over 200 deep learning, physical NWP, spatio-temporal GNN, and probabilistic models.
- **Surveyed Breadth:** Meta-survey synthesizing global benchmarks (NREL, Open-Meteo, PVGIS, Ausgrid).
- **Key Taxonomic Takeaway:** Within this reviewed corpus, Identifies lack of unified end-to-end edge-to-cloud smart home validation frameworks as an open research challenge.
- **Relevance to HEMS Architecture:** Module 1 & 2 (Taxonomy, Benchmark Standards & Probabilistic Metric Formulation).

### [P16] Jannah, N. et al. (2024)
- **Citation:** Jannah, N. et al. (2024). Recent Advances and Future Challenges of Solar Power Generation Forecasting. IEEE Access, 12, 185620-185642. DOI: 10.1109/access.2024.3496120
- **DOI:** ["Jannah]("Jannah)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Review Scope:** Systematic evaluation of deep learning architectures, feature engineering methods, and weather radar integration in solar forecasting.
- **Taxonomic Framework:** Systematic review, taxonomy classification, and error metric benchmarking (RMSE, MAE, MAPE, CRPS) across modern ML/DL models.
- **Surveyed Breadth:** Meta-analysis covering global public datasets (NREL, GEFCom, Solcast, Open-Meteo).
- **Key Taxonomic Takeaway:** Within this reviewed corpus, Confirms lack of lightweight explainable models suitable for real-time edge microcontrollers.
- **Relevance to HEMS Architecture:** Module 2 (Forecasting Metric Foundations & Probabilistic Baseline Design).

### [P38] Haghighat, M. et al. (2025)
- **Citation:** Haghighat, M. et al. (2025). Applications of Explainable Artificial Intelligence (XAI) and interpretable Artificial Intelligence (AI) in smart buildings and energy savings in buildings: A systematic review. Journal of Building Engineering, 107, 112542. DOI: 10.1016/j.jobe.2025.112542
- **DOI:** ["Haghighat]("Haghighat)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Review Scope:** Comprehensive review of XAI methodologies (SHAP, LIME, Grad-CAM, Integrated Gradients) across smart building energy management systems.
- **Taxonomic Framework:** Systematic literature survey and PRISMA meta-analysis of over 150 XAI publications in building energy sectors.
- **Surveyed Breadth:** Meta-survey synthesizing global building energy benchmarks.
- **Key Taxonomic Takeaway:** Within this reviewed corpus, Identifies lack of human-centric conversational interfaces (LLMs) to explain XAI metrics to non-technical users.
- **Relevance to HEMS Architecture:** Module 4 (XAI Taxonomy & Methodological Benchmarks for Smart Buildings).

### [P50] Arslan, M. et al. (2026)
- **Citation:** Arslan, M. et al. (2026). Large language models in building energy applications: a survey. Energy and Buildings, 352, 116800. DOI: 10.1016/j.enbuild.2025.116800
- **DOI:** ["Arslan]("Arslan)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Review Scope:** Systematic survey of Large Language Models (LLMs) and Multimodal LLMs applied to smart building energy modeling, control, and user interaction.
- **Taxonomic Framework:** Systematic PRISMA review and architectural taxonomy covering prompt engineering, RAG, autonomous agents, and building digital twins.
- **Surveyed Breadth:** Meta-analysis synthesizing over 100 recent publications in AI building energy systems.
- **Key Taxonomic Takeaway:** Within this reviewed corpus, Identifies lack of hardware-grounded edge IoT integrations connecting LLM reasoning to physical microcontrollers.
- **Relevance to HEMS Architecture:** Module 6 (LLM Smart Grid Taxonomy, RAG Design Patterns, and Agentic Workflow Standards).

### [P52] Zhang, L. et al. (2025)
- **Citation:** Zhang, L. et al. (2025). Opportunities of applying Large Language Models in building energy sector. Renewable and Sustainable Energy Reviews, 214, 115558. DOI: 10.1016/j.rser.2025.115558
- **DOI:** ["Zhang]("Zhang)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Review Scope:** Comprehensive analysis of opportunities, technical barriers, and safety risks of deploying LLMs across building energy life-cycles.
- **Taxonomic Framework:** Systematic state-of-the-art review and conceptual framework analysis covering simulation generation, code synthesis, and conversational advisory.
- **Surveyed Breadth:** Meta-survey of global building energy literature and commercial smart home AI tools.
- **Key Taxonomic Takeaway:** Within this reviewed corpus, Confirms the critical need for hybrid systems that couple LLM reasoning with deterministic optimization solvers.
- **Relevance to HEMS Architecture:** Module 6 (Architectural Justification for LLM + Mathematical Optimization Coupling).

### [P54] Rezaei, Z. et al. (2026)
- **Citation:** Rezaei, Z. et al. (2026). From systematic evidence to agentic architectures: A systematic review and framework for large language model–driven smart grids. Energy and AI, 25, 100853. DOI: 10.1016/j.egyai.2026.100853
- **DOI:** ["Rezaei]("Rezaei)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Review Scope:** Fragmented literature and lack of formal architectural taxonomy for deploying LLMs in mission-critical smart grid and HEMS operations.
- **Taxonomic Framework:** Systematic literature review (PRISMA framework) synthesizing over 120 papers and proposing a 4-tier Agentic Smart Grid Architecture (Perception, Reasoning, Tool-Calling, Execution).
- **Surveyed Breadth:** Meta-survey synthesizing global smart grid and building energy AI literature.
- **Key Taxonomic Takeaway:** Within this reviewed corpus, Directly highlights the gap between high-level agentic LLM reasoning and low-level microcontroller hardware execution.
- **Relevance to HEMS Architecture:** Module 6 (Agentic Architecture Design: Perception, Reasoning, Execution Framework).

### [P55] Biswal, B. et al. (2024)
- **Citation:** Biswal, B. et al. (2024). Review on smart grid load forecasting for smart energy management using machine learning and deep learning techniques. Energy Reports, 12, 1240-1258. DOI: 10.1016/j.egyr.2024.09.056
- **DOI:** ["Biswal]("Biswal)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Review Scope:** Comprehensive benchmarking and comparative evaluation of statistical, machine learning, and deep learning algorithms for smart grid STLF.
- **Taxonomic Framework:** Systematic review and meta-analysis of regression trees, SVM, ARIMA, LSTM, Transformer, and ensemble models across various forecasting horizons.
- **Surveyed Breadth:** Meta-analysis covering standard open datasets (ISO-NE, PJM, UCI Household, Pecan Street).
- **Key Taxonomic Takeaway:** Within this reviewed corpus, Confirms the challenge of edge deployment of deep forecasting models on low-power microcontrollers.
- **Relevance to HEMS Architecture:** Module 2 (Literature Benchmark Comparison Table for Load Forecasting Models).

### [P56] Chandel, S. S. et al. (2023)
- **Citation:** Chandel, S. S. et al. (2023). Review of deep learning techniques for power generation prediction of industrial solar photovoltaic plants. Solar Compass, 8, 100061. DOI: 10.1016/j.solcom.2023.100061
- **DOI:** ["Chandel]("Chandel)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Review Scope:** Comparative evaluation of deep learning models (RNN, LSTM, GRU, CNN, Autoencoders) in capturing non-linear meteorological impacts on solar PV generation.
- **Taxonomic Framework:** Systematic review and meta-analysis of data preprocessing, feature selection, decomposition techniques, and deep forecasting architectures.
- **Surveyed Breadth:** Meta-analysis synthesizing utility-scale and rooftop PV datasets globally.
- **Key Taxonomic Takeaway:** Within this reviewed corpus, Utility plant focus; does not examine single-home rooftop PV integrated with household smart scheduling.
- **Relevance to HEMS Architecture:** Module 1 & Module 2 (Deep Learning Preprocessing & Solar Architecture Benchmarks).

### [P57] Ren, F. et al. (2022)
- **Citation:** Ren, F. et al. (2022). A review on the integration and optimization of distributed energy systems. Renewable and Sustainable Energy Reviews, 162, 112440. DOI: 10.1016/j.rser.2022.112440
- **DOI:** ["Ren]("Ren)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Review Scope:** Review of multi-energy system integration (PV, BESS, thermal storage, heat pumps, EVs) and mathematical optimization paradigms.
- **Taxonomic Framework:** Comprehensive taxonomy and comparative analysis of deterministic, stochastic, robust, and metaheuristic optimization methods.
- **Surveyed Breadth:** Global survey of distributed energy systems and community microgrid testbeds.
- **Key Taxonomic Takeaway:** Within this reviewed corpus, Highlights the need for lightweight edge-executable scheduling algorithms with real-time hardware feedback.
- **Relevance to HEMS Architecture:** Module 3 (Mathematical Optimization Taxonomy & Multi-Device Constraints Formulation).

### [P58] Machlev, R. et al. (2022)
- **Citation:** Machlev, R. et al. (2022). Explainable Artificial Intelligence (XAI) techniques for energy and power systems: Review, challenges and opportunities. Energy and AI, 9, 100169. DOI: 10.1016/j.egyai.2022.100169
- **DOI:** ["Machlev]("Machlev)
- **Evidence Status:** DOI/Metadata Verified & Extraction Audited
- **Review Scope:** Foundational review of Explainable AI (XAI) algorithms and their technical suitability across power system operations and forecasting.
- **Taxonomic Framework:** Comprehensive technical taxonomy and benchmarking of SHAP (Tree/Kernel/Deep), LIME, Integrated Gradients, Layer-wise Relevance Propagation (LRP), and Counterfactuals.
- **Surveyed Breadth:** Meta-survey synthesizing power system and smart grid AI applications.
- **Key Taxonomic Takeaway:** Within this reviewed corpus, Directly calls for real-time edge implementations of SHAP and conversational user interfaces in residential smart homes.
- **Relevance to HEMS Architecture:** Module 4 (Foundational Theoretical Framework for SHAP & Local/Global XAI Metrics).