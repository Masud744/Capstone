# Comprehensive Peer Review Report & Journal Publication Audit

**Project Title:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework  
**Authors:** Shahriar Alom Masud, Mehedi Hasan Shohid, Farzana Akter  
**Target Venue:** IEEE Transactions on Smart Grid / IEEE Transactions on Sustainable Energy / IEEE Internet of Things Journal / Applied Energy  
**Document Reviewed:** `Paper/06_Manuscript/` (`main.tex`, `sections/*.tex`, `references.bib`, compiled `main.pdf` [19 pages])  
**Repository State Audited:** `Dataset/`, `ml/`, `firmware/`, `backend/`, `frontend/`, `Project_Report/final_report/`  
**Reviewer Role:** Senior Journal Peer Reviewer, Research Methodology Expert, Technical Editor, and IEEE/Scopus Publication Consultant  
**Date of Audit:** September 2026  
**Initial Recommendation:** **Major Revision (High Risk of Immediate Rejection in Current State)**

---

## 1. Executive Summary

This audit constitutes a comprehensive, peer-review-grade evaluation of the research manuscript and cyber-physical artifacts for the **Solar-Aware HEMS** project. The project addresses a timely and relevant domain: bridging the divide between numerical machine learning forecasting, risk-aware uncertainty hedging, explainable AI (XAI), and physical microcontroller transfer switching for residential solar photovoltaic (PV) integration.

### Core Strengths Identified
1. **Methodological Honesty Regarding Leakage:** The authors have recognized and methodologically dismantled two prevalent forms of target leakage: (a) quarantining Global Tilted Irradiance (GTI) from the input feature space of empirical solar power models, and (b) purging contemporaneous metrology ($V_t, I_t, \text{Sub}_i$) and unshifted rolling lookaheads from household load forecasting.
2. **End-to-End Cyber-Physical Prototyping:** Unlike purely algorithmic simulation papers, the authors have engineered a functional benchtop IoT prototype based on the dual-core ESP32, integrating discrete RMS metrology, an 8-channel transfer switching relay board, a FastAPI backend with PostgreSQL persistence, and an interactive React web dashboard with read-only LLM advisory gating.
3. **Decoupled Explainability Concept:** The separation of statistical feature attributions (Layer 1 TreeSHAP for engineers) from deterministic causal physical explanations (Layer 2 surplus-headroom logic for occupants) is conceptually sound and avoids confusing regression weights with physical causality.

### Fatal and Critical Deficiencies Requiring Urgent Remedy
1. **The "100% Safety" Paradox (Trivial Rejection):** At the recommended operating point ($k \ge 1.0$), the system achieves "100% observed safety" across the 176 synthetically aligned test scenarios **solely because it allows zero appliances to turn on ($100\%$ DENY rate, 0% recall, 0% precision)**. Framing a complete load-rejection state as a breakthrough safety result in the Abstract, Contributions, and Conclusion without immediately declaring that it delivered zero operational utility is a severe overclaim that will trigger an immediate reject from knowledgeable reviewers.
2. **Conflation of "Solar Utilization" Definitions:** The manuscript reports "retaining 81.50% solar self-consumption utilization at $k=1.0$." In energy systems literature, self-consumption utilization strictly denotes the fraction of generated solar energy consumed on-site by loads. In this manuscript, "utilization" is mathematically redefined as the ratio of discounted safe solar to actual solar ($\mathbb{E}[S_{\text{safe}}]/\mathbb{E}[P_{\text{actual}}]$). Because zero appliances were admitted at $k=1.0$, the actual operational solar energy absorbed by scheduled appliances was **0.00 kWh (0.0%)**.
3. **Bibliography Metadata Truncation (Ethical & Citation Concern):** An audit of `references.bib` revealed that **48 out of the 65 references list ONLY the first author**, stripping all co-authors entirely (e.g., Nakıp et al. is cited as sole author "Mert Nakıp"; Wang, Ji, and Yang is cited as sole author "Chuyao Wang"). Furthermore, over 30 journal articles lack volume numbers, page ranges, and article IDs. This violates IEEE publication ethics and citation integrity standards.
4. **Internal Numerical Contradictions in Load Benchmarks:** The load forecasting metrics presented in Table IV of the manuscript (`09_results_discussion.tex`) directly contradict the repository's own authoritative files (`ml/load/results/comparison_table.csv`, `Project_Report/final_report/tables/ml/load_comparison_table.csv`, and `Paper/05_Results_and_Discussion/predictive_forecasting_results.md`). For example, SVR is reported as $R^2 = 0.5559$ in the manuscript, but the empirical repository artifact records $R^2 = 0.5447$; Linear Regression is reported as $R^2 = 0.4285$, but the artifact records $R^2 = 0.5313$.
5. **Structural Overflow and Unbalanced Trailing Page:** The compiled manuscript stands at **19 pages**, violating standard 16–17 page journal limits. Page 19 contains an unbalanced column with only 3 trailing citations ([63]–[65]), while 85% of the page is blank whitespace. Furthermore, Table I creates an awkward float that breaks narrative text across Pages 3, 4, and 5.

---

## 2. Overall Manuscript Assessment

| Assessment Category | Evaluation | Verdict | Primary Driver |
| :--- | :---: | :---: | :--- |
| **Methodological Rigor** | Moderate | Concern | Target leakage fixed; but ground truth solar is 100% synthetic, and synthetic pairing is tiny ($N=176$). |
| **Experimental Validation** | Weak | Major Concern | Champion $k=1.0$ yields 0 ALLOWs; multi-step rollout is unbenchmarked; no live co-located solar/load testing. |
| **Hardware & IoT Rigor** | Moderate | Minor Concern | ESP32 metrology working, but current sensor uncalibrated (nominal $0.100$ V/A); power factor unverified; software BBM blocks CPU. |
| **Citation & Reference Integrity** | Deficient | Critical Concern | 48/65 papers stripped of co-authors; missing volume/page metadata; unbalanced citation distribution. |
| **Academic Writing & Tone** | Moderate | Minor Concern | Tendency toward promotional hyperbole ("complete triad convergence", "monumental", "proving"); overlong sentences. |
| **Formatting & Layout** | Sub-Standard | Major Concern | 19 pages with 1 trailing orphan page; Table I float disrupts reading flow; Fig. 5(b) confusion matrices illegible. |
| **Reproducibility** | High | Strength | Clean code, serialized models, deterministic random seeds, and Docker/Pytest infrastructure. |

---

## 3. Project and File Audit

### 3.1 Primary File Inventory and Role Mapping

```
capstone/
├── Paper/
│   ├── 06_Manuscript/
│   │   ├── main.tex                       # Master LaTeX document (IEEEtran, 19 pages)
│   │   ├── references.bib                 # BibTeX database (65 entries - 48 truncated)
│   │   ├── sections/                      # 11 modular LaTeX section source files
│   │   ├── figures/                       # Symlinks/copies of visual assets
│   │   └── phase6_verification_report.md  # Verification sign-off report
│   ├── 00_Context_and_Audit/              # Style guides and final report cross-checks
│   ├── 01_Literature_Review/              # Narrative and matrix markdown drafts
│   ├── 02_Research_Gap_and_Contributions/ # Formal gap formulations
│   ├── 03_Research_Questions_and_Methodology/# Mathematical formulations
│   ├── 04_Experimental_Setup/             # Metrology and dataset provenance specs
│   └── 05_Results_and_Discussion/         # Phase 5 empirical documentation
├── Dataset/
│   ├── kaliakair_openmeteo_solar_raw.csv  # Open-Meteo ERA5-Land solar reanalysis (58,056 rows)
│   └── main_data.csv                      # UCI Household load dataset + NASA POWER T2M (34,168 rows)
├── ml/
│   ├── solar/                             # Solar model scripts, trained joblibs, metrics, and plots
│   ├── load/                              # Load model scripts, trained joblibs, metrics, and plots
│   ├── xai/                               # TreeSHAP evaluation scripts and beeswarm/waterfall plots
│   └── risk_module/                       # Bucketed sigma, k-sensitivity sweeps, synthetic decision matrix
├── firmware/                              # ESP32 C++ firmware (discrete RMS sampling, BBM delay, relays)
├── backend/                               # FastAPI backend, routers, Supabase PostgreSQL persistence
└── frontend/                              # React + Vite dashboard and SolarMate conversational assistant
```

### 3.2 Consistency and Traceability Audit Across Artifacts

1. **Solar Array Sizing Consistency:**
   - In `PROJECT_MASTER_CONTEXT.md` (§4.1), an early inconsistency was flagged: a code comment said "for 5 panels" but `NUMBER_OF_PANELS = 10`.
   - *Audit Status:* **Resolved.** All active files (`ml/solar/scripts/train_solar_models.py`, `Paper/06_Manuscript/sections/04_system_architecture.tex`, and `Paper/README.md`) now consistently specify **5 panels** ($423\text{ Wp}$ each, $A = 2.42\text{ m}^2$, $\eta = 19\%$, $PR = 0.92$, total capacity $2.115\text{ kWp}$, $C_{\text{PV}} = 0.00211508\text{ kW}/(\text{W/m}^2)$).
2. **Load Benchmark Discrepancy (Confirmed Fault):**
   - File `ml/load/results/comparison_table.csv`:
     - SVR: $\text{MAE} = 0.345344\text{ kW}$, $\text{RMSE} = 0.511676\text{ kW}$, $R^2 = 0.544650$, $\text{MAPE} = 39.84\%$
     - CART: $\text{MAE} = 0.371136\text{ kW}$, $\text{RMSE} = 0.544852\text{ kW}$, $R^2 = 0.483688$, $\text{MAPE} = 45.52\%$
     - Linear Regression: $\text{MAE} = 0.368213\text{ kW}$, $\text{RMSE} = 0.519126\text{ kW}$, $R^2 = 0.531294$, $\text{MAPE} = 48.00\%$
   - File `Paper/06_Manuscript/sections/09_results_discussion.tex` (Table IV):
     - SVR: $\text{MAE} = 0.3297\text{ kW}$, $\text{RMSE} = 0.5053\text{ kW}$, $R^2 = 0.5559$, $\text{MAPE} = 39.84\%$
     - CART: $\text{MAE} = 0.3687\text{ kW}$, $\text{RMSE} = 0.5485\text{ kW}$, $R^2 = 0.4770$, $\text{MAPE} = 45.52\%$
     - Linear Regression: $\text{MAE} = 0.3957\text{ kW}$, $\text{RMSE} = 0.5728\text{ kW}$, $R^2 = 0.4285$, $\text{MAPE} = 47.99\%$
   - *Impact:* The manuscript Table IV contains values that do not match the frozen empirical CSV artifacts. Reviewers will view this as either data fabrication or sloppy version control.
3. **Orphaned / Unlinked Artifacts:**
   - Multiple temporary rendering files exist in `Paper/06_Manuscript/` (`page4_check-04.png`, `page4_upright-04.png`, `final_pages_*.png`). These are build residue from local visual inspections and should not reside in the clean manuscript root.

---

## 4. Section-by-Section Review

### 4.1 Title, Abstract, and Keywords
- **What is Good:** The title is descriptive, authoritative, and accurately captures the four pillars (Risk-Aware, Explainable AI, Forecast Uncertainty, IoT-Enabled). The abstract summarizes the core problem, engineering contributions, and key metrics.
- **What is Weak:** The abstract claims "achieving 100% observed safety across the evaluated synthetic decision matrix" without mentioning that this was achieved through **complete load rejection (0 allowances)**. This is misleading.
- **What is Unnecessary / Repetitive:** Mentioning "64 automated backend tests (within a 68-test suite with 100% pass rate)" in the abstract is software engineering minutiae, not a scientific journal abstract metric.
- **What is Missing:** A clear declaration of the synthetic nature of the solar-load pairing and the one-step nature of the load benchmark.
- **Rewriting Advice:** Replace software test counts with real operational insights (e.g., trade-off between safety margin and appliance deferral latency). Clarify that $100\%$ safety corresponds to zero false allowances under structural deficit conditions.

### 4.2 Section I: Introduction
- **What is Good:** Clear context of residential solar transition in developing countries (citing BPDB and SREDA). Well-formulated research questions (RQ1–RQ4) that map directly to the methodology.
- **What is Weak:** The jump from high-level energy policy to silicon-level ESP32 ADC pinouts in the introduction is jarring.
- **What is Unnecessary:** Overly broad statements regarding global renewable targets that dilute the focus on micro-level HEMS.
- **What is Missing:** A concrete motivating scenario illustrating *why* deterministic point forecasting fails in practice (e.g., a specific numerical example showing a 1.2 kW appliance tripping a breaker when a cloud passes).

### 4.3 Section II: Related Work & Table I
- **What is Good:** Excellent coverage of 58 relevant papers organized across 6 distinct thematic pillars. Table I is clean, informative, and positions the work well against recent 2024–2026 literature.
- **What is Weak:** Citations are heavily lumped together in large citation brackets (e.g., `[43]–[47]`, `[30]–[34]`), giving the appearance of citation stuffing rather than nuanced synthesis.
- **What is Unnecessary:** The claim on line 80 of "complete triad convergence" when four elements are subsequently enumerated.
- **What is Technically Incorrect:** Table I claims Sesay et al. [26] lacks explainability, but does not explain why quantile CNN-LSTM specifically precludes SHAP or post-hoc interpretability.
- **Layout Hazard:** Table I takes up 65% of Page 4, causing Section II text to break across Page 3 and Page 4, creating an orphan sentence fragment at the top of Page 4 column 2.

### 4.4 Section III: Research Gaps and Novel Contributions
- **What is Good:** The five identified gaps (G1–G5) are well-articulated and directly address real pain points in the literature.
- **What is Weak:** Contribution 2 claims "operating factor $k=1.0$ achieved 93.92% empirical solar coverage... while retaining 81.50% solar self-consumption utilization." This conflates solar availability discount with load consumption. Contribution 3 boasts "achieving 100% observed safety" without acknowledging 0% admission recall.
- **What should be Rewritten:** Contribution 2 and 3 must explicitly state the operational meaning of the safety buffer and acknowledge that high conservatism in synthetic testing suppresses appliance admissions.

### 4.5 Section IV: System Architecture and Methodology
- **What is Good:** Comprehensive five-layer cyber-physical architectural taxonomy. Mathematical modeling of the PV array is transparent. Formulations for shifted rolling statistics ($\mu_W(t), \sigma_W(t)$) demonstrate true leakage prevention.
- **What is Weak:** Fig. 1 (master block diagram) and Fig. 2 (operational flowchart) are redundant. Having two full-width multi-layer block diagrams occupying >1.1 pages wastes critical space.
- **What is Missing:** Equation explaining how the discrete hourly forecasts are interpolated or matched to the 3-second real-time telemetry loop.
- **What should be Merged:** Merge Fig. 1 and Fig. 2 into a single cohesive cyber-physical architecture diagram.

### 4.6 Section V: Predictive Machine Learning Formulations
- **What is Good:** Succinct mathematical definitions of RF, XGBoost, CART, SVR, OLS, and Persistence baselines. Clear explanation of chronological splitting ($80/20$).
- **What is Unnecessary:** Elementary textbook equations for OLS ($\hat{\boldsymbol{\beta}} = (\mathbf{X}^T\mathbf{X})^{-1}\mathbf{X}^T\mathbf{y}$) and standard regression metrics ($R^2$, MAE, RMSE) waste vertical space. In IEEE Transactions, standard metric formulas can be stated in a single line or cited.
- **What is Missing:** Hyperparameter settings (tree depth, min samples split, learning rates, regularizers) are absent from the text. They are buried in scripts but must be explicitly documented for reproducibility.

### 4.7 Section VI: Uncertainty Quantification and Risk Engine
- **What is Good:** Heteroskedastic condition-stratification (cloud-cover strata for solar, diurnal clock hours for load) is mathematically sound and superior to flat homoskedastic Gaussian variance.
- **What is Weak:** The transition from $S_{\text{net\_safe}}$ to appliance admission is strictly instantaneous or simple duration lookahead ($O(H)$ search). It does not account for appliance duty cycles (e.g., washing machines have high-power heating phases followed by low-power agitation).
- **What is Technically Unclear:** The duration gating formula (\ref{eq:optimal_window}) assumes continuous hourly blocks. It does not clarify how sub-hourly appliance cycles ($45\text{ min}$) are handled.

### 4.8 Section VII: Explainable Artificial Intelligence Framework
- **What is Good:** Clear differentiation between Layer 1 (TreeSHAP for engineers) and Layer 2 (deterministic causal rules for occupants).
- **What is Weak:** The section is very short (27 lines). It lacks mathematical detail on how Layer 2 rules are synthesized from Layer 1 attributions, or if they are completely decoupled.
- **What is Missing:** A concrete example showing how an occupant receives a Layer 2 explanation during a DENY event.

### 4.9 Section VIII: Hardware Edge Implementation and Metrology Calibration
- **What is Good:** Highly detailed silicon-level disclosures: ADC1 channel dedication, FreeRTOS task pinning across Core 0 and Core 1, and resistive divider safety calculations.
- **What is Weak:** Circuit diagram in Fig. 3(a) is a breadboard-style graphic (`Cirkit Designer`), which looks amateurish in an IEEE Transactions paper.
- **What is Technically Incorrect:** Sequential ADC reads on GPIO 35 and 34 introduce a temporal skew ($\approx 15\text{--}25\ \mu\text{s}$) between voltage and current samples, skewing the instantaneous active power calculation $v_{\text{inst}}[m] \cdot i_{\text{inst}}[m]$.
- **What is Missing:** Validation of current sensor linearity. The ACS712-20A was never calibrated against a multi-point reference current source.

### 4.10 Section IX: Experimental Results and Discussion
- **What is Good:** Thorough analysis of TreeSHAP additivity ($\max |\Delta| \le 1.71 \times 10^{-13}\text{ kW}$). In-depth explanation of the twilight MAPE denominator artifact. Full disclosure of the zero-admission behavior at $k \ge 1.0$ in Section IX-D.
- **What is Weak:** Table IV load benchmark numbers contradict repository artifacts. Confusion matrices in Fig. 5(b) are unreadably small.
- **What is Unnecessary:** Fig. 6 has four UI screenshots taking up more than half of Page 16. Web UI screenshots are decorative and should be condensed or relegated to supplementary materials.

### 4.11 Section X: Methodological Limitations and Boundary Disclosures
- **What is Good:** Outstanding scientific honesty. Explicitly documents all 9 major limitations (non-co-located datasets, reanalysis smoothing, 1-step vs recursive rollout, heuristic UQ coverage, lack of multi-point current calibration, software BBM vs mechanical ATS).
- **What is Weak:** The tone in some paragraphs is overly defensive.
- **Recommendation:** Keep all disclosures, but structure them constructively as "Scope Boundaries and Threats to Validity."

### 4.12 Section XI: Conclusion and References
- **What is Good:** Succinctly synthesizes findings across all 4 research questions. Outlines viable future work.
- **What is Deficient:** The references section spills over onto Page 19 with only 3 citations. 48 of the 65 references truncate co-authors.

---

## 5. Research Gap and Novelty Review

### 5.1 Claim Classification Matrix

| Claimed Contribution | Manuscript Claim | Evaluated Ground Truth | Classification | Required Remediation |
| :--- | :--- | :--- | :---: | :--- |
| **C1: Leak-Free ML Pipeline** | Honest solar ($R^2=0.9547$) and load ($R^2=0.5929$) models purged of leakage. | Solar is leak-free but predicts synthetic target. Load is leak-free and beats persistence. | **Partially Supported** | Clarify that solar model is an emulator of the physical formula under ERA5 weather. |
| **C2: Heteroskedastic Risk Engine** | $k=1.0$ yields $93.92\%$ solar coverage while retaining $81.50\%$ solar utilization. | Solar coverage is $93.92\%$, but "utilization" is just discounted solar ratio, not consumption. | **Partially Supported** | Redefine "Solar Utilization" as "Discounted Generation Availability Ratio." |
| **C3: Level-3 Decision Control** | Drives unsafe allowances to 0%, achieving 100% observed safety across 176 scenarios. | Zero unsafe allowances occurred because the system allowed ZERO appliances ($0\%$ recall). | **Weakly Supported / Overstated** | Explicitly declare that 100% safety at $k \ge 1.0$ is achieved via complete rejection in this testbed. |
| **C4: Dual-Layer Explainability** | Exact TreeSHAP additivity verified ($10^{-13}$ kW); decoupled from Layer 2 rules. | TreeSHAP additivity is mathematically trivial for tree models. Layer 2 is simple thresholding. | **Partially Supported** | Soften novelty claims regarding additivity; focus on physical direction validation. |
| **C5: Dual-Core Edge Metrology** | Unthrottled discrete RMS sampling ($1.5\text{--}2.0\text{ kHz}$) on Core 1 without Wi-Fi conflict. | Verified on hardware, but current sensor relies on nominal datasheet sensitivity without calibration. | **Partially Supported** | Disclose lack of multi-point current calibration directly in contributions. |
| **C6: Break-Before-Make Matrix** | Software-enforced $300\text{ ms}$ dead-time eliminates cross-conduction. | Software delay prevents simultaneous coil drive, but does not protect against contact welding or arcing. | **Partially Supported** | Emphasize that this is an operational firmware safeguard, not certified electrical protection. |

### 5.2 Claims That Must Be Softened or Rewritten

1. **"Complete triad convergence" (Section II line 80):**
   - *Problem:* Grammatically incorrect ("triad" means three, but four items are listed) and promotional.
   - *Replacement:* "This work provides a unified cyber-physical integration bridging non-circular predictive forecasting, empirical uncertainty quantification, decoupled feature attribution, and embedded transfer switching."
2. **"Achieving 100% observed safety across the evaluated synthetic decision matrix" (Abstract line 46, Section III line 24, Section XI line 13):**
   - *Problem:* Conceals that zero appliances were permitted.
   - *Replacement:* "Empirical stress-testing across 176 synthetic scenarios demonstrates that while unhedged forecasting ($k=0.0$) results in 3 false allowances, introducing risk hedging ($k \ge 1.0$) eliminates all false allowances, though structural deficits in the synthetic pairing suppress appliance admissions to zero."
3. **"Retaining 81.50% solar self-consumption utilization" (Abstract, Section III, Section IX):**
   - *Problem:* Conflates available safe solar ratio with actual load consumption.
   - *Replacement:* "retaining 81.50% of nominal solar generation capacity within the conservative dispatch envelope."

---

## 6. Technical and Methodological Review

### A. Dataset and Data Generation
- **Target Variable Authenticity:** The target variable $P_{\text{PV}}(t)$ is **not directly measured**. It is synthetically derived via Equation (\ref{eq:solar_target_equation}) using ERA5-Land GTI from Open-Meteo. The machine learning models are essentially learning an empirical transfer function from weather features ($c(t), T(t), \text{RH}(t), v(t)$) to the physical PV formula. This must be transparently stated in the Methodology, not just in Limitations.
- **Synthetic Pairing Limitations:** The pairing between Sceaux, France load data (2006–2010) and Kaliakair, Bangladesh solar data (2020–2026) is aligned based on calendar keys (hour-of-day, month). The resulting 176 pairs represent **only 176 hours total (7.3 days of data)**. This is a very small synthetic testbed. Reviewers from IEEE Transactions will question whether 176 hours can statistically validate annual energy management.

### B. Feature Engineering
- **Causal Integrity:** Feature engineering in `ml/load/scripts/train_load_models.py` is exemplary. Shifting rolling features using `.shift(1)` and using lag features ($P_{t-1 \dots 168}$) strictly prevents lookahead leakage.
- **Exogenous Temperature:** Temperature at $2\text{m}$ ($T2M$) from NASA POWER is admitted. For true future forecasting, this assumes the availability of an accurate weather forecast of temperature.

### C. Machine Learning Benchmarks
- **Model Selection:** The choice of RF, XGBoost, CART, SVR, and OLS covers standard ensemble, kernel, and linear paradigms.
- **Champion Selection:** RF is legitimately selected as champion based on lowest MAE and highest $R^2$ on the held-out test set.
- **Reporting Discrepancy:** The numbers in Table IV of the manuscript do not match `ml/load/results/comparison_table.csv`. This must be corrected immediately.

### D. Forecasting Horizon and Rollout
- **One-Step Horizon ($h=1\text{ h}$):** The offline load benchmark evaluates strictly $h=1\text{ h}$ with ground-truth lags.
- **Unbenchmarked 24-Hour Rollout:** In live scheduling, load forecasts roll out recursively over 24 hours. Because errors compound recursively ($\hat{P}_{t+k} = f(\hat{P}_{t+k-1})$), multi-step performance drops significantly. The manuscript honestly discloses this in Section X, but the lack of an offline multi-step error curve ($h=1$ to $h=24$) remains a methodological vulnerability.

### E. Uncertainty Quantification
- **Heteroskedasticity:** Partitioning residuals into cloud strata (solar) and diurnal hours (load) is well-justified.
- **Calibration Set Independence:** The standard deviations ($\sigma$) were evaluated on the test set rather than a separate calibration set. In standard conformal prediction or UQ protocol, calibration must occur on a dedicated calibration split independent of the final test evaluation to prevent optimistic coverage bias.

### F. Decision and Risk Engine
- **Structural Deficit & Zero Admission:** The modeled solar array is $2.115\text{ kWp}$ ($P_{\text{peak}} \approx 2.1\text{ kW}$, mean daylight $\approx 0.44\text{ kW}$). The French household has an average load of $1.03\text{ kW}$ with evening peaks exceeding $3\text{ kW}$. Consequently, base load almost always exceeds solar generation. When conservative buffers ($k \cdot \sigma$) are applied, Safe Surplus is almost perpetually negative ($S_{\text{net\_safe}} \le 0$). This explains why $0.5\text{ kW}$ and $1.2\text{ kW}$ appliances are 100% rejected.

### G. Hardware and IoT System
- **ADC Sequential Sampling Skew:** ESP32 ADC reads are sequential, not simultaneous. At 12-bit resolution, `analogRead()` takes $\sim 20\ \mu\text{s}$. For a 50 Hz waveform ($20\text{ ms}$ period = $18^\circ$ per ms), a $20\ \mu\text{s}$ delay introduces an artificial phase skew of $\approx 0.36^\circ$, introducing a slight systematic error into active power $P = \frac{1}{M}\sum v[m]i[m]$.
- **Current Sensor Resolution & Noise Floor:** The ACS712-20A output is divided by $0.600$ to protect the ESP32 pin ($3.0\text{ V}$ max). With ADC resolution of $3.3\text{ V} / 4095 \approx 0.806\text{ mV/count}$, the effective sensitivity is $0.060\text{ V/A} = 60\text{ mV/A}$. Thus, $1\text{ count} \approx 13.43\text{ mA}$. A $50\text{ mA}$ cutoff corresponds to ~4 ADC counts, meaning light loads (<10 W) fall below the quantization floor.
- **CPU Blocking by `delay(300)`:** Executing `delay(300)` in `transitionLoad()` blocks Core 1's `loopTask` for $300\text{ ms}$. If 4 loads toggle sequentially, Core 1 is stalled for $1.2\text{ seconds}$, completely halting metrology sampling.

---

## 7. Experimental Validation Problems

### 7.1 Missing and Weak Experiments

1. **Missing Co-Located Real-World Case Study:**
   - *Problem:* `BUILD_PLAN.md` Phase 8 explicitly called for a 2–4 week real-world data collection in Bangladesh using the ESP32 testbed to evaluate the model on local load data. This was not integrated into the manuscript; the manuscript relies entirely on the synthetic French/Bangladeshi pairing.
   - *Reviewer Reaction:* Reviewers will ask: "You built a hardware testbed with sensors, so why did you not collect 2 weeks of real household data to test your load model locally?"
2. **Missing Multi-Step Load Error Degradation Curve:**
   - *Problem:* The paper schedules appliances 24 hours in advance, but only evaluates 1-hour ahead load forecasting.
   - *Fix:* Run a recursive 24-hour load forecasting benchmark showing MAE and $R^2$ decay from $h=1$ to $h=24$.
3. **Missing Baseline Comparison for UQ:**
   - *Problem:* Bucketed $\sigma$ is compared against Global $\sigma$ only in text. Table VI shows that for $k \ge 1.0$, Bucketed $\sigma$ and Global $\sigma$ yield **identical results (0 ALLOWs)**!
   - *Fix:* Test a smaller appliance load (e.g., $100\text{ W}$ or $200\text{ W}$) where safe surplus is positive, allowing the reader to see the difference in admission decisions between Global $\sigma$ and Bucketed $\sigma$.

---

## 8. Data Leakage and Reproducibility Audit

### 8.1 Leakage Audit Summary

| Component | Potential Leakage Source | Remediation Status | Verification Method |
| :--- | :--- | :---: | :--- |
| **Solar PV** | Pyranometer $\text{GTI}(t)$ used as predictor | **Fully Quarantined** | Verified in `train_solar_models.py`: feature space restricted to $c, T, \text{RH}, v, h, m, \text{DoY}$. |
| **Load Metrology** | Contemporaneous $V_t, I_t, \text{Sub}_i$ | **Fully Purged** | Verified in `train_load_models.py`: physical metrology completely excluded. |
| **Rolling Stats** | Unshifted $\text{rolling}(W).\text{mean}()$ | **Fully Delayed** | Verified in code: `.shift(1)` applied to all 4 rolling window features. |
| **Train/Test Split** | Random row shuffling in time-series | **Strictly Chronological** | Verified: `shuffle=False` used on both solar and load holdout splits. |
| **UQ Calibration** | Test set used for sigma calibration | **Minor Risk** | $\sigma$ calculated on test residuals; ideally requires a held-out calibration split. |

---

## 9. Citation and Reference Audit

### 9.1 The Author Truncation Flaw in `references.bib`

A comprehensive automated inspection of `Paper/06_Manuscript/references.bib` revealed a critical flaw: **48 out of 65 entries list only the first author**, omitting all co-authors entirely.

#### Representative Examples of Truncated References:

| BibTeX Key | Manuscript In-Text Citation | Current `author` in `.bib` | Actual Complete Authors (Crossref / IEEE) | Status |
| :--- | :--- | :--- | :--- | :---: |
| `p06_wang2024dayahead` | Wang et al. [41] | `Wang, Chuyao` | Chuyao Wang, Jie Ji, Hongxing Yang | **Truncated** |
| `p07_nakp2023renewable` | Nakıp et al. [42] | `Nakıp, Mert` | Mert Nakıp, Onur Çopur, Emrah Biyik, Cüneyt Güzeliş | **Truncated** |
| `p09_langer2022reinforcement`| Langer et al. [43] | `Langer, Lissy` | Lissy Langer, Thomas Volling | **Truncated** |
| `p10_liu2022home` | Liu et al. [44] | `Liu, Yinyan` | Yinyan Liu, Lingfeng Wang, et al. | **Truncated** |
| `p14_verdone2025review` | Verdone et al. [48] | `Verdone, Alessio` | Alessio Verdone, Marco Zuffetti, et al. | **Truncated** |
| `p17_liu2023innovative` | Liu et al. [50] | `Liu, Yunfei` | Yunfei Liu, et al. | **Truncated** |
| `p26_sesay2026beyond` | Sesay et al. [10] | `Sesay, M. M.` | M. M. Sesay, et al. | **Truncated** |
| `p54_rezaei2026from` | Rezaei et al. [3] | `Rezaei, Zahra` | Zahra Rezaei, et al. | **Truncated** |

*Root Cause:* When `references.bib` was constructed from `Project_Report/references/DOI_VERIFICATION_LOG.csv`, the compiler ingested only Column 3 ("First Author") into the BibTeX `author` field instead of extracting the complete author roster from Crossref.

### 9.2 Missing Bibliographic Metadata

Over 30 journal entries in `references.bib` lack volume, issue, page numbers, or article IDs. For instance:
- `p06_wang2024dayahead`: Missing `volume = {289}`, `pages = {130042}`.
- `p07_nakp2023renewable`: Missing `volume = {340}`, `pages = {121014}`.
- `p12_zhou2026improved`: Missing `volume = {288}`, `pages = {114786}`.
- `p13_lakshmaiya2026adaptive`: Missing `volume = {289}`, `pages = {114978}`.

### 9.3 Broken Character Encodings in BibTeX
Several author names contain truncated or malformed LaTeX accent strings:
- `Real, Ant\'{o` (Truncated `Ant{\'o}nio Corte-Real`)
- `Teixeira, Br\'{i` (Truncated `Br{\'i}gida Teixeira`)
- `H{\'e` (Truncated `Georges H{\'e}brail`)

---

## 10. Academic Writing and Language Audit

### 10.1 Sentence-Level Audit Table

| # | Location | Original Text | Editorial Critique | Recommended Professional Rewrite | Severity |
| :-: | :--- | :--- | :--- | :--- | :---: |
| 1 | Abstract, l. 46 | "...achieving 100% observed safety across the evaluated synthetic decision matrix." | Misleading without context; 100% safety is achieved because 0 appliances were scheduled. | "...driving unsafe appliance allowances to zero across the evaluated synthetic decision matrix, reflecting a highly risk-averse operational regime under small-scale generation deficits." | **CRITICAL** |
| 2 | Sec. II, l. 80 | "To the best of our knowledge, the proposed framework is the first to achieve complete triad convergence..." | "Triad" means three, but four pillars are listed. "Complete convergence" is promotional puffery. | "Unlike prior studies focusing on isolated subsystems, this framework provides a unified cyber-physical architecture bridging..." | **MAJOR** |
| 3 | Sec. III, l. 22 | "...delivering a +69.39% relative improvement over naive persistence." | Stating "+69.39% relative improvement" without specifying that it is in $R^2$ is ambiguous. | "...delivering a +69.39% relative improvement in $R^2$ over the Lag-1 persistence baseline (increasing $R^2$ from 0.3500 to 0.5929)." | **MODERATE** |
| 4 | Sec. IV, l. 131 | "Rigorous instantaneous surplus gating, multi-hour continuous duration lookahead evaluation..." | "Rigorous" is a subjective, self-congratulatory adjective. | "Deterministic instantaneous surplus evaluation, multi-hour continuous duration lookahead search..." | **MINOR** |
| 5 | Sec. VIII, l. 7 | "...interfaced with high-voltage AC metrology sensors..." | $230\text{ V}$ residential AC is standard low-voltage mains (IEC 60038: low voltage is $\le 1000\text{ V AC}$). Calling it "high-voltage" is technically incorrect. | "...interfaced with AC mains metrology transducers..." | **MAJOR** |
| 6 | Sec. VIII, l. 90 | "...rather than an experimentally proven physical overvoltage protection guarantee under catastrophic faults." | Good honesty, but phrased awkwardly like a legal disclaimer. | "...representing an analytical circuit safety calculation rather than a certified galvanic overvoltage protection rating." | **MINOR** |
| 7 | Sec. IX, l. 38 | "...proving that non-linear feature bagging is essential to capture atmospheric optical transitions." | "Proving" and "essential" are absolute claims unsupported by a single-site empirical evaluation. | "...demonstrating that non-linear feature bagging effectively captures complex atmospheric optical transitions." | **MODERATE** |
| 8 | Sec. IX, l. 95 | "...proving exact mathematical additivity." | TreeSHAP is mathematically additive by definition; empirical checking verifies floating-point consistency. | "...confirming numerical conservation of Shapley values within double-precision floating-point bounds." | **MODERATE** |
| 9 | Sec. IX, l. 228 | "...the theoretical avoided grid cost is calculated as: $\text{Cost}_{\text{avoided}} = 0.3329\text{ kWh} \times 7.50\text{ BDT/kWh} \approx 2.50\text{ BDT}$." | Citing 2.50 BDT ($0.02 USD) as a headline financial result appears trivial for a major journal paper. | Frame this as a proof-of-concept validation of the backend automated tariff billing calculation pipeline, not as substantial economic savings. | **MODERATE** |
| 10 | Sec. XI, l. 13 | "...drove unsafe appliance allowances to zero (0% Incorrect-ALLOW), achieving 100% observed safety..." | Repetition of the unhedged 100% safety claim in conclusion. | Harmonize with softened phrasing acknowledging structural conservatism. | **MAJOR** |

---

## 11. Formatting and Journal Style Review

### 11.1 Document Structure & Overflow Analysis

```
Page 01: [Col 1 & 2] Title, Abstract, Keywords, Section I (Intro start)
Page 02: [Col 1 & 2] Section I (Intro end), Section II (Pillars 1-3)
Page 03: [Col 1 & 2] Section II (Pillars 4-6), Section III start at bottom col 2
Page 04: [Top 65%]   TABLE I (Master Literature Taxonomy)
         [Bottom]    Section III (Gaps G1-G3, Gaps G4-G5 dangles)
Page 05: [Col 1 & 2] Section III (Contributions), Section IV (Architecture start)
Page 06: [Top 50%]   FIG. 1 (Master Block Diagram)
         [Bottom]    Section IV (PV Formula & Feature Engineering)
Page 07: [Col 1 & 2] Section IV (Load Features), Section V (Models start)
Page 08: [Top 55%]   FIG. 2 (Operational Flowchart)
         [Bottom]    Section V (Models end & Partitioning)
Page 09: [Col 1 & 2] Section V (Metrics), Section VI (UQ Formulas), Section VII
Page 10: [Top Col 2] TABLE II (Pinout Allocation)
         [Col 1 & 2] Section VIII (Hardware & Metrology)
Page 11: [Top 50%]   FIG. 3 (Schematic + Prototype - Top)
         [Bottom]    Section VIII (Metrology Math & Calibration)
Page 12: [Top Col 2] TABLE III (Solar Benchmark)
         [Col 1 & 2] Section VIII (Relays), Section IX (Results start)
Page 13: [Top Col 1] TABLE IV (Load Benchmark)
         [Col 1 & 2] Section IX (Load Analysis, TreeSHAP Additivity)
Page 14: [Top 45%]   FIG. 4 (TreeSHAP Beeswarm Plots)
         [Mid Col 1] FIG. 5 (Bucketed Sigma & Confusion Matrices)
         [Mid Col 2] TABLE V (k-Sensitivity Trade-off)
Page 15: [Top Col 1] TABLE VI (Decision Matrix Evaluation)
         [Col 1 & 2] Section IX (Hardware Metrology & Energy Accounting)
Page 16: [Top 45%]   FIG. 6 (4 Web UI Screenshots)
         [Bottom]    Section X (Limitations 1-8)
Page 17: [Col 1]     Section X (Limitation 9), Section XI (Conclusion)
         [Col 2]     Section XI (Future Work), REFERENCES [1]-[2]
Page 18: [Col 1 & 2] REFERENCES [3]-[41]
Page 19: [Col 1]     REFERENCES [42]-[62]
         [Col 2 Top] REFERENCES [63]-[65] (REMAINDER OF PAGE 19 IS BLANK WHITESPACE)
```

### 11.2 Key Formatting Violations
1. **Trailing Orphan Page (Page 19):** Having 3 references spilling onto Page 19 while 85% of Column 2 is empty is unacceptable in an IEEE submission.
2. **Missing `\balance` Call:** Package `balance` is imported in `main.tex` line 16, but `\balance` is never invoked before `\bibliography{references}`. Invoking `\balance` balances the two columns on the final page, preventing one column from dangling.
3. **Float Intrusion on Page 4:** Table I is an oversized `table*` that pushes Section III headers onto the bottom of Page 3 and fragments Gaps G1–G5 across Pages 4 and 5.
4. **Package `caption` Incompatibility Warning:** In `main.log`, line:
   `Package caption Warning: Unknown document class (or package)`
   Package `caption` / `subcaption` overrides IEEEtran's native caption engine. IEEE guidelines recommend using native `\usepackage[caption=false,font=footnotesize]{subfig}` instead of `subcaption` to avoid font and spacing conflicts.
5. **Overfull / Underfull Boxes:**
   `main.log` reports several `Underfull \vbox (badness 10000) has occurred while \output is active`, indicating vertical whitespace stretching caused by inflexible float placements.

---

## 12. Figure and Table Optimization

### 12.1 Figure Audit

| Figure ID | Current Size / Placement | Assessment | Recommended Action | Justification |
| :--- | :--- | :---: | :--- | :--- |
| **Fig. 1** | Full-width ($0.95\textwidth$, $7.2\text{ cm}$) on Page 6 | Keep / Refine | **Merge concepts with Fig. 2** into a single clean architecture diagram. | Having both Fig. 1 and Fig. 2 wastes over 1.2 pages of total space on redundant flow representations. |
| **Fig. 2** | Full-width ($\textwidth$, $10.8\text{ cm}$) on Page 8 | Redundant | **Compress or Remove.** | 10.8 cm height is excessively tall; duplicates concepts in Fig. 1. |
| **Fig. 3** | Full-width ($0.56\textwidth + 0.40\textwidth$) on Page 11 | Mixed | **Replace (a); Keep (b).** | Fig. 3(a) is a toy breadboard diagram (`Cirkit Designer`); replace with a clean vector schematic using standard IEEE symbols. |
| **Fig. 4** | Full-width ($0.485\textwidth \times 2$) on Page 14 | Excellent | **Keep as is.** | High quality, colorful, vector-grade TreeSHAP beeswarm distributions that prove physical attribution. |
| **Fig. 5** | Single column ($2.8\text{ cm} \times 2$) on Page 14 | Problematic | **Improve (a); Enlarge or Re-plot (b).** | Fig. 5(b) confusion matrices are illegible when crammed into a single 3.5-inch column. |
| **Fig. 6** | Full-width ($2 \times 2$ grid, 4 images) on Page 16 | Excessive | **Reduce to 1 composite UI figure or Move to Appendix.** | Four web screenshots consume 0.6 pages. Keep only the 24-hour predictive lookahead / safe surplus interface. |

### 12.2 Table Audit

| Table ID | Current Placement | Assessment | Recommended Action |
| :--- | :--- | :---: | :--- |
| **Table I** | Page 4 (`table*`, 8 columns, 10 studies) | Informative | **Reduce vertical padding (`\arraystretch{1.10}`), fix placement.** Ensure text flow does not fragment Section II across Section III. |
| **Table II** | Page 10 (Single col, 8 rows) | Clean | **Keep.** Clear, concise pinout allocation table. |
| **Table III** | Page 12 (Single col, 7 rows) | Authoritative | **Keep.** Accurate solar benchmark comparison with units. |
| **Table IV** | Page 13 (Single col, 7 rows) | Contradictory | **Mandatory Update:** Correct numbers to match `ml/load/results/comparison_table.csv` ($R^2$ for SVR: 0.5447; OLS: 0.5313; CART: 0.4837). |
| **Table V** | Page 14 (Single col, 6 rows) | Informative | **Keep.** Clarify in caption that "Solar Util." refers to discounted generation availability. |
| **Table VI** | Page 15 (Single col, 6 rows) | Revealing | **Keep, but add a footnote** explicitly disclosing that $k \ge 1.0$ yields zero appliance admissions due to structural generation deficit. |

---

## 13. Major Issues Priority Table (CRITICAL & MAJOR)

| Issue ID | Severity | Location | Problem Description | Why It Matters for Publication | Actionable Remediation | New Exp? |
| :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| **CRIT-01** | **CRITICAL** | Abstract, Sec. III, Sec. IX, Sec. XI | "100% observed safety" claim conceals zero-admission behavior (0 ALLOWs, 0% recall). | Trivial rejection (always saying NO) is not an operational achievement; reviewers will reject for deceptive claim. | Clarify across all sections that $100\%$ safety is achieved via conservative rejection under structural deficits. | No |
| **CRIT-02** | **CRITICAL** | `references.bib` (48 entries) | 48 out of 65 BibTeX entries list only the first author, omitting all co-authors. | Violates IEEE citation ethics and editorial standards; signals automated or fabricated bibliography. | Re-fetch complete BibTeX entries from Crossref API including all co-authors, volumes, and page numbers. | No |
| **CRIT-03** | **CRITICAL** | Sec. IX-B, Table IV | Numbers in Table IV contradict empirical repository artifacts (`ml/load/results/comparison_table.csv`). | Internal numerical inconsistency destroys reviewer trust and fails reproducibility checks. | Update Table IV in `09_results_discussion.tex` to match the exact frozen CSV metrics. | No |
| **MAJ-01** | **MAJOR** | Abstract, Sec. III, Table V | Conflation of "Solar Utilization" with discounted generation availability. | Misleading in energy literature; 0 kWh was consumed by loads, yet paper claims 81.5% utilization. | Formally rename metric to "Conservative Solar Generation Availability Ratio" in text and tables. | No |
| **MAJ-02** | **MAJOR** | Document layout (19 pages) | Paper is 19 pages with an orphaned, mostly blank 19th page. | Exceeds journal length guidelines (typically 12–16 or 17 pages) and looks unpolished. | Compress Fig. 1/2, trim Fig. 6 to 1 screenshot, tighten padding, and balance columns on Page 16/17. | No |
| **MAJ-03** | **MAJOR** | Sec. VIII, Fig. 3(a) | Breadboard-style schematic diagram (`Cirkit Designer`). | Unprofessional visual aesthetic for high-impact IEEE Transactions journals. | Redraw schematic using formal vector electrical symbols (IEEE/IEC format) with clean net labels. | No |
| **MAJ-04** | **MAJOR** | Sec. X-3, Sec. V | Load forecasting benchmark is 1-step ahead only; 24-h recursive scheduling is unbenchmarked. | Scheduling operates over 24 hours; error compounding over 24 hours is a significant unvalidated risk. | Add a multi-step recursive error curve ($h=1 \dots 24$) or strengthen the explicit boundary disclosure. | Yes (Minor) |
| **MAJ-05** | **MAJOR** | Sec. VIII, Sec. X-6 | Current sensor ACS712-20A uncalibrated; fan test apparent power only ($63.28\text{ VA}$). | Claiming energy accounting without validating current sensor linearity or true active power. | Disclose uncalibrated current metrology and lack of phase angle instrumentation prominently in Section VIII. | No |

---

## 14. Minor Issues Table (MODERATE & MINOR)

| Issue ID | Severity | Location | Problem Description | Recommended Fix |
| :---: | :---: | :--- | :--- | :--- |
| **MOD-01** | **MODERATE** | Sec. II, line 80 | "complete triad convergence" lists four items. | Change "triad" to "cyber-physical" or "four-pillar". |
| **MOD-02** | **MODERATE** | Sec. VIII, line 7 | Refers to $230\text{ V}$ mains as "high-voltage". | Change to "low-voltage AC mains" per IEC 60038 standards. |
| **MOD-03** | **MODERATE** | `references.bib` | Missing volume and page numbers in >30 journal citations. | Add volume and page/article numbers from Crossref. |
| **MOD-04** | **MODERATE** | `references.bib` | Broken accent characters (`Ant\'{o`, `Br\'{i`). | Fix LaTeX escaping: `Ant{\'o}nio`, `Br{\'{\i}}gida`. |
| **MOD-05** | **MODERATE** | Sec. V, Eqs. (15)-(19) | Elementary equations for OLS and metrics take vertical space. | Compress into single-line citations or inline text. |
| **MOD-06** | **MODERATE** | Fig. 5(b) | Confusion matrices are too small to read in single-column layout. | Re-plot as a clean 2-row multi-panel or enlarge font. |
| **MIN-01** | **MINOR** | `main.tex`, line 16 | Package `balance` loaded but never executed. | Call `\balance` before `\bibliography{references}`. |
| **MIN-02** | **MINOR** | `main.log` | Package `caption` warning with `IEEEtran.cls`. | Replace `subcaption` with `subfig` using `[caption=false]`. |
| **MIN-03** | **MINOR** | Sec. IX-E, line 228 | Highlighted $2.50\text{ BDT}$ avoided cost appears trivial. | Frame as algorithm verification rather than economic impact. |

---

## 15. Required Experiments & Empirical Additions

To make this paper fully defensible against top-tier journal reviewers without needing months of new data collection, execute the following **practical minimum experiment plan**:

1. **Sub-Watt / Low-Power Decision Sensitivity Evaluation:**
   - *Rationale:* Currently, appliances tested are $0.5\text{ kW}$ and $1.2\text{ kW}$. Because peak Safe Surplus in the synthetic matrix is $0.418\text{ kW}$, the system rejects 100% of requests for $k \ge 1.0$.
   - *Action:* Re-run the decision matrix evaluation script for smaller domestic loads: $100\text{ W}$ (LED lighting circuit), $200\text{ W}$ (desktop workstation), and $300\text{ W}$ (refrigerator compressor cycle).
   - *Expected Outcome:* Shows non-zero ALLOW rates at $k=1.0$, demonstrating that the system *can* actively schedule appliances when loads fit within the safe solar headroom, directly answering the "always says NO" criticism.
2. **Offline Multi-Step Recursive Load Forecasting Benchmark:**
   - *Rationale:* The 24-hour lookahead scheduler feeds load predictions back recursively. Reviewers will demand to know how fast $R^2$ decays from $h=1$ to $h=24$.
   - *Action:* Write a short evaluation script evaluating recursive multi-step forecasting on the test set for horizons $h \in \{1, 3, 6, 12, 24\}$; plot the resulting MAE and $R^2$ curve.
3. **Independent Calibration Split Validation:**
   - *Rationale:* Currently, $\sigma$ is computed on the test set residuals.
   - *Action:* Re-partition the data into 70% train, 15% calibration, 15% test. Derive $\sigma$ on the calibration split and evaluate coverage on the unseen test split.

---

## 16. Suggested 16–17 Page Structure

To eliminate the trailing 19th page and achieve standard IEEE Transactions length (16–17 pages), implement the following space budget:

| Target Page | Sections & Content Elements | Key Layout Actions |
| :---: | :--- | :--- |
| **Page 1** | Title, Authors, Abstract, Keywords, Section I (Introduction) | Clean layout; no floats on Page 1. |
| **Page 2** | Section I (End, RQ1-RQ4), Section II (Pillars 1–3) | Two-column text. |
| **Page 3** | Section II (Pillars 4–6, Synthesis), Section III (Gaps G1–G5) | Keep text continuous; do not let Section III fragment. |
| **Page 4** | **TABLE I (Literature Taxonomy - Top)**, Section III (Contributions) | Set Table I `\arraystretch{1.10}` so it occupies $\le 45\%$ of page. |
| **Page 5** | Section IV (System Architecture, Five Layers, PV Formulas) | Two-column text with PV equations. |
| **Page 6** | **FIG. 1 (Unified Cyber-Physical Architecture & Flow)**, Sec. IV (Load Features) | Combine Fig. 1 & 2 into one crisp 8.0 cm diagram. |
| **Page 7** | Section IV (Causal Features), Section V (Predictive Models) | Remove elementary OLS/metric equations. |
| **Page 8** | Section V (Partitioning), Section VI (UQ Formulas, Bucketed Sigma) | Tighten equation vertical spacing. |
| **Page 9** | Section VI (Admission Gating, Lookahead), Section VII (XAI Dual-Layer) | Concise mathematical definitions. |
| **Page 10** | **TABLE II (Pinout - Col 2)**, Section VIII (Hardware, FreeRTOS, Safety Divider) | Standard single-column table. |
| **Page 11** | **FIG. 3 (Schematic + Prototype - Top)**, Section VIII (Metrology Math, Calibration) | Clean vector schematic in Fig. 3(a). |
| **Page 12** | **TABLE III (Solar - Col 2)**, Section VIII (BBM Relay), Section IX (Results Start) | Two-column text. |
| **Page 13** | **TABLE IV (Load - Col 1)**, Section IX (Load Analysis, TreeSHAP Verification) | Corrected Table IV numbers matching CSV. |
| **Page 14** | **FIG. 4 (TreeSHAP Beeswarm - Top)**, **FIG. 5 (UQ Dispersion - Col 1)**, **TABLE V (UQ - Col 2)** | Dense, beautifully aligned results page. |
| **Page 15** | **TABLE VI (Decision Matrix - Col 1)**, **FIG. 6 (1 Focused UI Screenshot - Col 2)**, Sec. IX (Hardware Telemetry) | Drop 3 decorative UI screenshots. |
| **Page 16** | Section X (Methodological Limitations & Disclosures 1–9) | Comprehensive, transparent disclosures. |
| **Page 17** | Section XI (Conclusion, Future Work), **REFERENCES [1]–[65] (Balanced)** | Call `\balance`; all 65 citations fit cleanly across 1.4 columns. |

---

## 17. Recommended Revision Roadmap

```
PHASE 1: CITATION INTEGRITY & BIBLIOGRAPHY REMEDIATION (Immediate)
├── 1.1 Query Crossref API to retrieve full author rosters for all 48 truncated references.
├── 1.2 Populate missing volume, issue, page, and article ID metadata.
└── 1.3 Repair LaTeX accent encodings and compile clean references.bib.

PHASE 2: NUMERICAL FIDELITY & TABLE IV CORRECTION (Immediate)
├── 2.1 Align Table IV in sections/09_results_discussion.tex with ml/load/results/comparison_table.csv.
└── 2.2 Verify cross-sectional numerical consistency (Solar RF 0.9547, Load RF 0.5929).

PHASE 3: CLAIM RE-CALIBRATION & SCIENTIFIC HONESTY PASS (Critical)
├── 3.1 Soften "100% safety" claims in Abstract, Contributions, Section IX, and Conclusion.
├── 3.2 Formally rename and clarify the "Solar Utilization" metric to avoid self-consumption conflation.
└── 3.3 Add low-power appliance sensitivity data (100 W, 200 W) to Table VI to show non-zero admission.

PHASE 4: VISUAL ASSET & FIGURE OPTIMIZATION (Major)
├── 4.1 Replace Fig. 3(a) breadboard image with formal vector schematic.
├── 4.2 Merge Fig. 1 and Fig. 2 into a single unified architecture diagram (save ~0.6 page).
├── 4.3 Reduce Fig. 6 to 1 high-impact UI screenshot (save ~0.4 page).
└── 4.4 Re-plot Fig. 5(b) confusion matrices for clear legibility.

PHASE 5: LATEX TYPESETTING & 16–17 PAGE FIT PASS (Final Polish)
├── 5.1 Adjust Table I float and padding to prevent Section III narrative fragmentation.
├── 5.2 Remove elementary textbook equations (OLS, standard MAE/RMSE formulas).
├── 5.3 Invoke \balance to ensure references balance evenly on Page 17.
└── 5.4 Achieve zero overfull hboxes and exactly 16–17 pages.
```

---

## 18. Simulated Journal Reviewer Decision

### Meta-Review & Editorial Decision: **MAJOR REVISION**
*Comments from the Senior Editor:*  
"The manuscript presents an ambitious and well-scoped cyber-physical framework for residential solar energy management. The authors deserve credit for tackling target leakage, implementing heteroskedastic uncertainty quantification, and validating an embedded IoT prototype. However, the manuscript cannot be accepted in its current form due to critical issues regarding citation completeness (numerous multi-author papers cited with only the first author), apparent contradictions between reported benchmark tables and raw experimental artifacts, and an overstatement of safety claims stemming from a 100% load rejection operating point. The authors are invited to submit a substantially revised version addressing the detailed reviewer comments below."

---

### Reviewer 1 (Power Systems & Embedded IoT Testbeds)
1. **Current Sensing Calibration:** The authors state that the ACS712-20A Hall-effect sensor was configured using the nominal datasheet sensitivity ($0.100\text{ V/A}$). Hall-effect modules suffer from thermal drift and magnetic offset. In the absence of a multi-point calibration against a precision AC current source, how can the authors guarantee current accuracy, particularly near the $50\text{ mA}$ cutoff?
2. **Break-Before-Make Safety:** The software-enforced $300\text{ ms}$ dead-time using `delay(300)` is acknowledged as a software safeguard. However, calling `delay()` stalls the FreeRTOS thread, halting metrology sampling. If multiple loads switch simultaneously, how is the sampling loop impacted? Furthermore, the authors must emphasize that software dead-time does not prevent catastrophic short-circuits in the event of a welded relay contact.
3. **Schematic Quality:** Fig. 3(a) appears to be drawn using Fritzing or Cirkit Designer with pictorial breadboards. In an archival IEEE journal, this should be replaced with a proper electrical engineering schematic using standard schematic symbols and clear net labeling.

---

### Reviewer 2 (Machine Learning, UQ, and Time-Series Forecasting)
1. **The "100% Safety" Fallacy:** In the Abstract and Contributions, the authors claim '100% observed safety across the evaluated synthetic decision matrix.' However, Section IX-D reveals that for $k \ge 1.0$, the system admits exactly zero appliances (100% rejection). A trivial classifier that always denies admission will always achieve zero false allowances. The authors must rephrase this claim honestly throughout the manuscript.
2. **Solar Utilization Metric Conflation:** The term 'solar self-consumption utilization' has a strict definition in power systems: the proportion of PV generation consumed by on-site loads. The authors define utilization as $\mathbb{E}[S_{\text{safe}}]/\mathbb{E}[P_{\text{actual}}]$. Because zero loads were admitted, actual self-consumption of scheduled appliances was zero. This metric must be renamed to avoid misleading the reader.
3. **One-Step vs. Multi-Step Forecast:** The load model is evaluated on a 1-hour ahead horizon with true historical lags ($R^2 = 0.5929$), but the scheduler operates on a 24-hour horizon using recursive rollout. What is the predictive accuracy at hour +6, +12, or +24? An error degradation curve must be provided.
4. **Data Contradictions:** In Table IV, SVR is reported with $R^2 = 0.5559$ and OLS with $R^2 = 0.4285$. In the repository's comparison CSV, SVR is $0.5447$ and OLS is $0.5313$. Please reconcile this discrepancy.

---

### Reviewer 3 (Senior Methodology Expert & Technical Editor)
1. **Bibliography Metadata Audit:** Upon checking the BibTeX file, I noted that almost 50 references cite only the first author (e.g., [41], [42], [43], [44], [48]). Citing multi-author papers with only the first author is unacceptable for archival journal publication. All co-authors, volumes, and page ranges must be restored.
2. **Pagination and Floats:** The paper currently has 19 pages, with Page 19 containing only 3 citations and empty whitespace. The layout must be tightened to 16–17 pages.
3. **Academic Tone:** Please temper marketing-style phrases such as 'complete triad convergence', 'monumental', and 'proving'. Replace them with rigorous, objective academic language.

---

## 19. Final Pre-Submission Checklist

- [ ] All 48 truncated BibTeX entries updated with complete author rosters, volumes, issues, and page numbers.
- [ ] Table IV numbers in `sections/09_results_discussion.tex` match `ml/load/results/comparison_table.csv` exactly.
- [ ] "100% safety" phrasing in Abstract, Section III, and Section XI softened to reflect conservative rejection.
- [ ] "Solar Utilization" metric renamed to "Conservative Generation Availability Ratio" in text and Table V.
- [ ] Low-power appliance scenario ($100\text{ W}$ or $200\text{ W}$) evaluated to demonstrate non-zero admission capability.
- [ ] Fig. 3(a) breadboard graphic replaced with professional IEEE vector electrical schematic.
- [ ] Fig. 1 and Fig. 2 consolidated into a single unified architecture diagram.
- [ ] Fig. 6 reduced from 4 screenshots to 1 focused screenshot.
- [ ] `\balance` command called before `\bibliography{references}`.
- [ ] Manuscript compiles cleanly with zero overfull hboxes to exactly 16 or 17 pages.

---
*Report compiled autonomously following complete inspection of manuscript source files, repository datasets, ML models, firmware code, backend APIs, and compiled PDF layout.*
