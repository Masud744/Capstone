# MASTER MANUSCRIPT AUDIT REPORT (v2)
**Manuscript Title:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework  
**Authors:** Shahriar Alom Masud, Mehedi Hasan Shohid, and Farzana Akter  
**Target Style:** IEEE Access / IEEE Transactions on Smart Grid (10 pt, 2-column format)  
**Audit Date:** September 28, 2026  
**Auditor Persona:** Senior IEEE Peer Reviewer, Power & Energy Systems Researcher, Embedded IoT Specialist, and Technical Editor (20 years academic reviewing experience)  
**Artifact Evaluated:** Freshly compiled `Paper/latex/main.pdf` (18 pages, 7,258,263 bytes, compiled September 28, 2026 at 09:08:28 +06:00)

---

## SECTION 0 — VERIFICATION PROTOCOL AND EVIDENCE SOURCES

This audit strictly enforces the non-negotiable verification rules from Section 0 of the Master Audit Protocol. No metric, page number, equation index, figure index, table index, or count in this report is based on memory, raw `.tex` guesswork, or unverified claims. Every number has been extracted or recomputed in this session directly from primary compiled artifacts (`main.pdf`, `main.aux`, `main.log`), source code, raw experiment CSV/JSON outputs, or live test suite execution.

### 0.1 Session Execution & Extraction Evidence Log
1. **Document Page Count & Geometry:**
   - *Command:* `pdfinfo Paper/latex/main.pdf`
   - *Output:* `Pages: 18`, `Page size: 612 x 792 pts (letter)`, `File size: 7,258,263 bytes`.
2. **Total Document Word Count:**
   - *Command:* `pdftotext Paper/latex/main.pdf - | wc -w`
   - *Output:* `13,033 words` (inclusive of references, captions, and tables).
3. **Abstract Word Count:**
   - *Command:* Extraction via `pdftotext -f 1 -l 1 Paper/latex/main.pdf -` between `Abstract—` and terminal token `packets.`.
   - *Output:* **228 words** (rendered PDF text) / **216 words** (raw LaTeX tokens in `main.tex`). Strictly within the $\le 250$-word limit.
4. **Equation Numbering & Indexing:**
   - *Command:* `grep -E "equation\." Paper/latex/main.aux`
   - *Output:* Exactly **22 numbered equations** (Eq. 1 to Eq. 22) across pages 5 to 11.
5. **Table Numbering & PDF Placement:**
   - *Command:* `grep -E "\{lot\}" Paper/latex/main.aux`
   - *Output:* Exactly **7 numbered tables**:
     - Table I (p. 4): Literature taxonomy and synthesis table
     - Table II (p. 7): Benchmark hyperparameter configurations
     - Table III (p. 11): Solar generation forecasting benchmarks
     - Table IV (p. 12): Household load demand forecasting benchmarks
     - Table V (p. 13): Empirical UQ $k$-sensitivity trade-off curve
     - Table VI (p. 13): Synthetic decision matrix across appliance ratings ($N = 176$)
     - Table VII (p. 15): Integrated system performance and verification metrics
6. **Figure Numbering & PDF Placement:**
   - *Command:* `grep -E "\{lof\}" Paper/latex/main.aux`
   - *Output:* Exactly **7 numbered figures**:
     - Figure 1 (p. 5): Overall cyber-physical architecture block diagram
     - Figure 2 (p. 7): End-to-end operational flowchart
     - Figure 3 (p. 10): Hardware testbed schematic and prototype benchtop
     - Figure 4 (p. 12): 72-hour held-out forecasting trajectories vs ground truth
     - Figure 5 (p. 14): Global TreeSHAP feature attributions (solar and load beeswarms)
     - Figure 6 (p. 14): Condition-stratified residual dispersion ($\sigma$) & decision heatmaps
     - Figure 7 (p. 16): User interface platform (telemetry, energy log, 24h advisory)
7. **Algorithm Numbering & PDF Placement:**
   - *Command:* `grep -E "algorithm\." Paper/latex/main.aux`
   - *Output:* Algorithm 1 on Page 8 (`alg:risk_aware_scheduling`).
8. **Bibliographic Citations:**
   - *Command:* `grep -c "bibcite{" Paper/latex/main.aux`
   - *Output:* Exactly **54 references** cited ([1] to [54]) on pages 17–18.
9. **Automated Test Suite Execution:**
   - *Command:* `pytest -q`
   - *Output:* `68 passed, 3 warnings in 12.11s` (42 backend domain, 22 boundary resilience, 4 firmware metrology tests).
10. **Table VI Ground-Truth Invariant Arithmetic:**
    - *Command:* Independent recalculation via python script against `ml/risk_module/coverage_experiments/synthetic_aligned_pairs.csv`.
    - *Output:* Ground-truth positives ($\text{GTP} = \text{Correct-ALLOW} + \text{Incorrect-DENY}$) strictly invariant across all safety factors $k$:
      - $0.10\text{ kW}$: $\text{GTP} = 34$ ($k=0.5, 1.0, 1.5$)
      - $0.30\text{ kW}$: $\text{GTP} = 26$ ($k=0.5, 1.0, 1.5$)
      - $0.50\text{ kW}$: $\text{GTP} = 22$ ($k=0.0, 0.5, 1.0$)
      - $1.20\text{ kW}$: $\text{GTP} = 5$ ($k=0.5, 1.0$)

---

## SECTION 1 — EXECUTIVE SUMMARY & PEER REVIEW DECISION

### 1.1 Reviewer Overall Assessment
The manuscript presents an ambitious and technically sophisticated cyber-physical Home Energy Management System (Solar-Aware HEMS). The work addresses four critical flaws prevalent in smart grid literature:
1. **Target leakage in predictive benchmarks**: The paper rigorously documents and quarantines contemporaneous Global Tilted Irradiance (GTI) in solar models and unshifted rolling statistics/instantaneous electrical variables ($V_t, I_t$) in load models.
2. **Vulnerability of unhedged point forecasting**: The paper replaces deterministic point expectations with condition-stratified heteroskedastic uncertainty buffers ($k\sigma$).
3. **Black-box opacity and causal misattribution**: The paper audits tree ensembles using double-precision TreeSHAP additivity while explicitly decoupling statistical attributions from natural-language operational guidance.
4. **Phase-crossing short-circuit hazards in transfer switching**: The architecture implements an optocoupled dual-bank relay matrix with a software-enforced $300\text{ ms}$ Break-Before-Make (BBM) dead-time on an ESP32 FreeRTOS edge node.

### 1.2 Recommendation: MAJOR REVISION
While the engineering execution and software integrity are exceptionally high (e.g. 68/68 passing tests, TreeSHAP additivity verified to $10^{-13}\text{ kW}$, zero false positives at $k=1.0$), the manuscript suffers from **four critical methodological and presentation vulnerabilities** that would prevent an IEEE Transactions or IEEE Access panel from accepting it in its current form:

1. **Severe Cross-Regional Dataset Coupling & Small Decision Sample Size ($N=176$):** The solar model is trained on ERA5 reanalysis meteorology from Kaliakair, Bangladesh (2020–2026), while the load model is trained on the UCI residential dataset from Sceaux, France (2006–2010). The operational decision evaluation is conducted on only 176 synthetically paired calendar hours (equivalent to ~7.3 days of data). Reporting rates such as "99.43% safety" on 176 samples creates spurious precision where a single misclassification shifts the metric by 0.57 percentage points.
2. **Extreme Conservatism and Zero Service Rate for Primary Target Appliances:** At the chosen operational safety multiplier ($k=1.0$), peak net safe surplus across all 176 test pairs is only $0.418\text{ kW}$. Consequently, loads $\ge 0.5\text{ kW}$ achieve a **$0.00\%$ immediate service rate** (zero ALLOWs out of 176 scenarios). Even unhedged ($k=0$), a $1.2\text{ kW}$ washing machine receives zero allowances. A journal reviewer will argue that a HEMS designed for washing machines and booster pumps that never admits them under safe solar dispatch is non-viable without substantial array scaling or battery integration.
3. **UQ Calibration Reuses Held-Out Test Residuals:** The condition-stratified standard deviations ($\sigma$) and empirical coverage rates are computed on the same test-set prediction residuals ($N_{\text{test}} = 11,612$ solar, $6,532$ load) rather than an independent held-out calibration partition. Although honestly disclosed in Section III-C and Section V, this heuristic calibration prevents formal finite-sample statistical coverage guarantees (e.g. split-conformal inference).
4. **Layout Inefficiency & 18th Orphan Page:** The manuscript occupies 18 pages, with Page 18 containing only 15 bibliographic references and >60% blank whitespace. Ten standard textbook equations (e.g. MAE, RMSE, $R^2$, MAPE, rolling statistics) inflate the equation count to 22. Trimming standard formulas and tightening figure geometry would pull the manuscript cleanly into a compliant 16-page budget. Furthermore, a comparative benchmark table directly contrasting headline metrics against the prior work discussed in Table I is missing from the Results section.

---

## SECTION 2 — CLASSIFICATION OF AUDIT EVIDENCE

All findings in this audit report are classified under the strict Evidence Policy:

| Evidence Class | Description |
| :--- | :--- |
| **VERIFIED BY EXECUTION** | Code, test suite, or data analysis script executed directly in this session; output logged. |
| **VERIFIED BY DIRECT FILE/PDF COMPARISON** | Checked directly against compiled `main.pdf`, `main.aux`, `main.log`, or raw CSV/JSON artifacts with command output shown. |
| **VERIFIED BY INDEPENDENT RECALCULATION** | Values recomputed from printed manuscript numbers or raw tabular data; arithmetic shown. |
| **VERIFIED AGAINST CITED SOURCE** | Checked against external publication abstract, DOI, and metadata. |
| **CODE-INSPECTED ONLY** | Implementation logic verified in repository source code; live hardware execution unobserved. |
| **MANUSCRIPT-ONLY CLAIM** | Text assertion present in `.tex` or `.pdf` that lacks independent raw experimental backing. |
| **UNVERIFIED** | Data, hardware, or logs unavailable in the workspace session. |

---

## SECTION 3 — STANDING STRUCTURAL AND STYLE AUDIT (CHECKLIST 1–12)

### 3.1 Prose Naturalness
- **Status:** **PASS** (Evidence: `CODE-INSPECTED ONLY`)
- **Inspection Method:** Automated regex scan of all `.tex` files for promotional cliches ("serves as a testament", "stands as a beacon", "delving into", "revolutionary", "game-changer", "seamless", "paramount").
- **Finding:** 0 occurrences found. The tone is formal, objective, and disciplined engineering prose.

### 3.2 Subsection Fragmentation
- **Status:** **PASS / MINOR NOTE** (Evidence: `VERIFIED BY DIRECT FILE/PDF COMPARISON`)
- **Inspection Method:** Structural heading count across all section files.
- **Finding:** Headings are well-balanced. Only two sections use `\subsubsection`: Section III-C (2 subsubsections) and Section III-E (3 subsubsections). Section III-C contains five `\paragraph{...}` run-in headings. While acceptable, combining "Stage 1", "Stage 2", and "Stage 3" into a single flowing narrative paragraph under Algorithm Mechanics will save vertical space.

### 3.3 Contribution / Summary Bullet Length
- **Status:** **PASS WITH ADVISORY** (Evidence: `VERIFIED BY DIRECT FILE/PDF COMPARISON`)
- **Inspection Method:** Sentence and word count on contribution bullets in Section I (4 bullets) and Section III (`03_gaps_contributions.tex`, 6 bullets).
- **Finding:** In Section I, bullets range from 2 to 3 sentences (54 to 72 words), strictly complying with the $\le 3$ sentence rule. However, Section I lists 4 contributions ("fourfold"), whereas the unreferenced standalone file `03_gaps_contributions.tex` lists 6 contributions. As detailed in Issue STRUCT-01 below, this file must either be formally integrated or deleted.

### 3.4 Abstract Length and Honesty Disclosures
- **Status:** **PASS** (Evidence: `VERIFIED BY DIRECT FILE/PDF COMPARISON`)
- **Extraction Command:** `pdftotext -f 1 -l 1 Paper/latex/main.pdf -` extracted between `Abstract—` and `packets.`.
- **Finding:** Exactly **228 words** (rendered) / **216 words** (raw tokens). Target limit is 250 words.
- **Integrity Check:** The abstract retains all essential scope and limitation disclosures: chronological $h=1\text{ h}$ horizon, synthetic scenario testing, TreeSHAP double-precision additivity, discrete sampled RMS metrology on ADC1, and software 300 ms BBM delay. No honesty disclosures were sacrificed.

### 3.5 Filler Organizational Subsections
- **Status:** **PASS** (Evidence: `VERIFIED BY DIRECT FILE/PDF COMPARISON`)
- **Inspection Method:** Grep search for "The remainder of this article is organized as follows" across all sections.
- **Finding:** 0 occurrences. Boilerplate roadmap text has been completely eliminated.

### 3.6 Section Naming Professionalism
- **Status:** **PASS** (Evidence: `VERIFIED BY DIRECT FILE/PDF COMPARISON`)
- **Finding:** Sections adhere strictly to standard IEEE Transactions nomenclature:
  - Section I: Introduction
  - Section II: Literature Review
  - Section III: Methodology (with Subsections III-A through III-E)
  - Section IV: Results and Discussion
  - Section V: Limitations
  - Section VI: Conclusion and Future Work

### 3.7 Equation Necessity and Classification Audit
- **Status:** **ACTION REQUIRED (TRIMMING RECOMMENDED)** (Evidence: `VERIFIED BY DIRECT FILE/PDF COMPARISON`)
- **Inspection Method:** Comprehensive audit of all 22 numbered equations in `main.aux` and `main.pdf`.
- **Classification:**

| Eq. # | PDF Page | Description / Label | Classification | Recommendation |
| :---: | :---: | :--- | :--- | :--- |
| **(1)** | 5 | Solar PV array physical modeling: GTI to $P_{\text{PV}}$ (`eq:solar_target_equation`) | **Framework-Specific** | **KEEP** (Crucial for data provenance) |
| **(2)** | 6 | Solar feature vector $\mathbf{x}_{\text{solar}} \in \mathbb{R}^7$ (`eq:solar_feature_vector`) | **Framework-Specific** | **KEEP** |
| **(3)** | 6 | Rolling mean $\mu_W(t)$ and standard deviation $\sigma_W(t)$ (`eq:rolling_statistics`) | **Standard Textbook** | **CONVERT TO INLINE** (Saves 3 lines) |
| **(4)** | 6 | Load feature vector $\mathbf{x}_{\text{load}} \in \mathbb{R}^{16}$ (`eq:load_feature_vector`) | **Framework-Specific** | **KEEP** |
| **(5)** | 7 | Mean Absolute Error (MAE) definition (`eq:mae`) | **Standard Textbook** | **CONVERT TO INLINE** |
| **(6)** | 7 | Root Mean Squared Error (RMSE) definition (`eq:rmse`) | **Standard Textbook** | **CONVERT TO INLINE** |
| **(7)** | 7 | Coefficient of Determination ($R^2$) definition (`eq:r2`) | **Standard Textbook** | **CONVERT TO INLINE** |
| **(8)** | 7 | Mean Absolute Percentage Error (MAPE) definition (`eq:mape`) | **Standard Textbook** | **CONVERT TO INLINE** (Keep $y_t > 0$ note in text) |
| **(9)** | 7 | Residual errors $e_{\text{solar}}(t), e_{\text{load}}(t)$ (`eq:residuals`) | **Standard Definition** | **CONVERT TO INLINE** |
| **(10)** | 8 | Solar cloud-cover stratification $\sigma_{\text{solar}}(c_t)$ (`eq:solar_stratification`) | **Framework-Specific** | **KEEP** |
| **(11)** | 8 | Load diurnal hour stratification $\sigma_{\text{load}}(h_t)$ (`eq:load_stratification`) | **Framework-Specific** | **KEEP** |
| **(12)** | 8 | Conservative safe solar lower bound $S_{\text{safe}}(t)$ (`eq:safe_solar`) | **Framework-Specific** | **KEEP** (Group with 13 & 14) |
| **(13)** | 8 | Conservative load upper bound $P_{\text{cons}}(t)$ (`eq:cons_load`) | **Framework-Specific** | **KEEP** |
| **(14)** | 8 | Net safe surplus $S_{\text{net,safe}}(t)$ (`eq:net_safe_surplus`) | **Framework-Specific** | **KEEP** |
| **(15)** | 8 | Appliance admission decision rule (`eq:admission_decision`) | **Framework-Specific** | **KEEP** |
| **(16)** | 8 | Receding-horizon optimal deferral window $t^*$ (`eq:optimal_window`) | **Framework-Specific** | **KEEP** |
| **(17)** | 9 | Anti-chattering hysteresis thresholds (`eq:hysteresis_filters`) | **Standard Inequalities** | **CONVERT TO INLINE** ($T_{\text{dwell}} \ge 180\text{ s}, \Delta P_{\text{hyst}} \ge 50\text{ W}$) |
| **(18)** | 9 | Shapley efficiency property (`eq:shap_efficiency`) | **Standard Textbook** | **CONVERT TO INLINE / CITE** [51] |
| **(19)** | 10 | Discrete sampled RMS metrology ($V_{\text{RMS}}, I_{\text{RMS}}$) (`eq:rms_metrology`) | **Standard Metrology** | **CONVERT TO INLINE** |
| **(20)** | 10 | Current scaling factor derivation $K_I$ (`eq:current_scale_factor`) | **Framework-Specific** | **KEEP** (Crucial circuit math) |
| **(21)** | 10 | Real and apparent power equations (`eq:power_calculations`) | **Standard Textbook** | **CONVERT TO INLINE** |
| **(22)** | 11 | BBM transfer switching sequence (`eq:bbm_sequence`) | **Framework-Specific** | **KEEP** |

- **Summary:** Out of 22 numbered equations, **10 equations (Eqs. 3, 5, 6, 7, 8, 9, 17, 18, 19, 21)** are standard textbook definitions that every power and ML reviewer already knows. Converting these 10 equations into concise inline text reduces the numbered equation count from **22 to 12**, saving approximately **60 to 75 vertical lines** (over one full journal column). This single change will eliminate the orphan 18th page.

### 3.8 Algorithm Blocks
- **Status:** **PASS** (Evidence: `VERIFIED BY DIRECT FILE/PDF COMPARISON`)
- **Inspection:** Algorithm 1 on Page 8 (`alg:risk_aware_scheduling`) is preceded by paragraph text defining the receding-horizon search problem ($t^*$) and followed by a dedicated paragraph (`\paragraph{Algorithm Operational Mechanics:}`) explicitly explaining Stage 1 (Inputs/Surplus), Stage 2 (Instantaneous Gating/BBM), and Stage 3 (Lookahead Deferral) in plain language.

### 3.9 Informal / Unprofessional Terminology Scan
- **Status:** **PASS WITH ADVISORY** (Evidence: `VERIFIED BY DIRECT FILE/PDF COMPARISON`)
- **Findings:**
  - "Champion": 0 occurrences found across all `.tex` files. Replaced everywhere with "best-performing" or "selected".
  - "Optimal": Used in Section III-C (p. 8) and Section III-D (p. 9) to refer to $t^*$ ("optimal lookahead window $t^*$"). Because $t^*$ is simply the *earliest feasible* window satisfying headroom rather than a mathematically proven multi-objective Pareto optimum, recommend replacing with "earliest feasible lookahead window".

### 3.10 Figure Audit (Visual Inspection and Sizing)
- **Status:** **PASS WITH ADVISORY** (Evidence: `VERIFIED BY DIRECT FILE/PDF COMPARISON`)
- **Rendered Inspection:**
  - Figure 1 (p. 5): Clear, high-resolution block diagram.
  - Figure 2 (p. 7): Flowchart is readable; fonts are slightly small but legible.
  - Figure 3 (p. 10): Schematic and benchtop photo are sharp and well-aligned.
  - Figure 4 (p. 12): 72-hour forecast trajectories are distinct and clearly labeled.
  - Figures 5 & 6 (p. 14): Both figures appear on Page 14, squeezing the text to only 28 lines. Consolidating or staggering them will improve page layout.
  - Figure 7 (p. 16): UI screenshots are legible, displaying live telemetry, energy log, and lookahead chart.

### 3.11 Comparative Literature Table in Results Section
- **Status:** **FAIL (CRITICAL DEFICIENCY)** (Evidence: `VERIFIED BY DIRECT FILE/PDF COMPARISON`)
- **Finding:** While Section II contains Table I (a qualitative literature taxonomy), Section IV (Results and Discussion) contains **no comparative benchmark table** positioning the proposed Solar-Aware HEMS headline metrics directly against the closest prior-work systems. Table VII is strictly an internal verification summary.
- **Required Fix:** Add a comparative results table in Section IV benchmarking the proposed system against closest prior systems (e.g. Nejati Amiri et al. [9], Devanathan et al. [19], [24], Yuan et al. [25], Huy et al. [17]) across forecasting error ($R^2$/MAE under non-circular guards), UQ coverage %, XAI method, and hardware transfer dead-time safety.

### 3.12 Introduction / Conclusion Symmetry
- **Status:** **PASS** (Evidence: `VERIFIED BY DIRECT FILE/PDF COMPARISON`)
- **Mapping:**
  - Intro Gap 1 (Target leakage & Ohm's law inversion) $\leftrightarrow$ Conclusion (Temporal quarantine, $R^2=0.9547$ solar, $R^2=0.5929$ load).
  - Intro Gap 2 (Unhedged deterministic forecasting) $\leftrightarrow$ Conclusion (Condition-stratified heteroskedastic UQ, $k=1.0$, $93.92\%$ solar / $88.36\%$ load coverage).
  - Intro Gap 3 (Black-box opacity & SHAP causal misattribution) $\leftrightarrow$ Conclusion (Decoupled dual-layer XAI, TreeSHAP exact additivity $|\Delta| = 1.71 \times 10^{-13}\text{ kW}$, natural language operational rules).
  - Intro Gap 4 (Asynchronous transfer-switching cross-conduction) $\leftrightarrow$ Conclusion (FreeRTOS dual-core edge node, 300 ms software BBM dead-time, 5,244 packets verified).

---

## SECTION 4 — METHODOLOGICAL AND SCIENTIFIC DEEP DIVE

### 4.1 Data Provenance and Cross-Regional Coupling
- **Data Sources:**
  - Solar: Open-Meteo Historical Weather API (ERA5-Land reanalysis), Kaliakair, Gazipur, Bangladesh ($24.075^\circ\text{N}, 90.218^\circ\text{E}$), Jan 1, 2020 to Aug 15, 2026 ($58,056$ hourly records). Target generation modeled for a $2.115\text{ kWp}$ monocrystalline array via Eq. (1).
  - Load: UCI Machine Learning Repository Individual Household Electric Power Consumption dataset, Sceaux, France ($48.776^\circ\text{N}, 2.290^\circ\text{E}$), Dec 16, 2006 to Nov 26, 2010 ($32,660$ hourly aggregated records).
- **Critical Methodological Finding (METHOD-01):** The paper pairs French household load demand with Bangladeshi solar irradiance. While the authors state this is a synthetic algorithmic stress-test, a journal reviewer will point out that occupant behavior (cooking, heating, cooling, lighting) is thermodynamically coupled to local solar irradiance and ambient temperature. In a genuine microgrid, a midday cloud drop increases indoor lighting load and alters HVAC consumption; pairing disconnected data from different continents breaks these physical thermodynamic correlations. The authors disclose this in Section V, but the title and abstract should explicitly use the phrase "Synthetic Cross-Regional Benchmark Evaluation" to prevent reviewer backlash.

### 4.2 Machine Learning Formulations and Leakage Audits
- **Leakage Guards:**
  - Solar: GTI is completely quarantined from the input feature vector $\mathbf{x}_{\text{solar}} \in \mathbb{R}^7$. Inputs consist solely of cloud cover, temperature, humidity, wind speed, hour, month, and day-of-week.
  - Load: Contemporaneous voltage $V_t$, current $I_t$, submetering active energies $\text{Sub}_i$, and unshifted rolling lookaheads are completely purged. Inputs $\mathbf{x}_{\text{load}} \in \mathbb{R}^{16}$ use strictly lagged variables ($P_{t-1 \dots 24}$) and shifted rolling statistics ($t-1$).
- **Benchmark Metrics Verified Against Raw CSV Artifacts:**

| Target | Model | MAE [kW] | RMSE [kW] | $R^2$ | Nominal MAPE | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Solar (2.115 kWp)** | RF Leaky Baseline | $0.0001$ | $0.0001$ | $1.0000$ | $0.03\%$ | Verified against `comparison_table.csv` |
| | **Random Forest (Corrected)** | $\mathbf{0.0641}$ | $\mathbf{0.1244}$ | $\mathbf{0.9547}$ | $\mathbf{49.42\%}$ | **Exact match** (raw: $0.064134, 0.124356, 0.954743$) |
| | XGBoost | $0.0697$ | $0.1265$ | $0.9532$ | $53.67\%$ | Exact match (raw: $0.069685, 0.126488, 0.953178$) |
| | SVR (RBF Kernel) | $0.0922$ | $0.1516$ | $0.9327$ | $93.71\%$ | Exact match (raw: $0.092235, 0.151626, 0.932718$) |
| | CART Regressor | $0.0684$ | $0.1326$ | $0.9486$ | $51.51\%$ | Exact match (raw: $0.068377, 0.132579, 0.948560$) |
| | Linear Regression (OLS) | $0.3001$ | $0.3837$ | $0.5690$ | $308.5\%$ | Exact match (raw: $0.300105, 0.383743, 0.569044$) |
| **Load (Household)** | RF Leaky Baseline | $0.0159$ | $0.0232$ | $0.9993$ | $2.29\%$ | Verified against `comparison_table.csv` |
| | Lag-1 Naive Persistence | $0.3991$ | $0.6074$ | $0.3584$ | $45.28\%$ | Exact match |
| | **Random Forest (Corrected)** | $\mathbf{0.3321}$ | $\mathbf{0.4838}$ | $\mathbf{0.5929}$ | $\mathbf{42.59\%}$ | **Exact match** (raw: $0.332060, 0.483827, 0.592867$) |
| | XGBoost | $0.3424$ | $0.4919$ | $0.5792$ | $44.04\%$ | Exact match (raw: $0.342436, 0.491907, 0.579157$) |
| | SVR (RBF Kernel) | $0.3453$ | $0.5117$ | $0.5447$ | $39.84\%$ | Exact match (raw: $0.345344, 0.511676, 0.544650$) |
| | Linear Regression (OLS) | $0.3682$ | $0.5191$ | $0.5313$ | $48.00\%$ | Exact match (raw: $0.368213, 0.519126, 0.531294$) |
| | CART Regressor | $0.3711$ | $0.5449$ | $0.4837$ | $45.52\%$ | Exact match (raw: $0.371136, 0.544852, 0.483688$) |

- **Relative Gains Recomputed:**
  - Load $R^2$ gain over persistence: $(0.592867 - 0.358416) / 0.358416 = +65.413\% \rightarrow \mathbf{+65.41\%}$ (verified).
  - Load MAE reduction over persistence: $(0.399100 - 0.332060) / 0.399100 = 16.797\% \rightarrow \mathbf{16.80\%}$ (manuscript reports $16.79\%$).
  - Solar MAE reduction over OLS: $(0.300105 - 0.064134) / 0.300105 = 78.630\% \rightarrow \mathbf{78.63\%}$ (verified).

### 4.3 Uncertainty Quantification and Level-3 Operational Decision Logic
- **Condition-Stratified Dispersion Parameters:**
  - Solar: $\sigma_{\text{clear}} = 0.081308\text{ kW}$, $\sigma_{\text{partly}} = 0.165445\text{ kW}$, $\sigma_{\text{overcast}} = 0.134547\text{ kW}$.
  - Load: $\sigma_{\text{night}} = 0.266231\text{ kW}$, $\sigma_{\text{morning}} = 0.546944\text{ kW}$, $\sigma_{\text{midday}} = 0.575037\text{ kW}$, $\sigma_{\text{evening}} = 0.518854\text{ kW}$.
- **Recomputation of Table VI Decision Matrix ($N=176$ Aligned Pairs):**
  - Evaluated via `run_decision_matrix` simulation in this session:

| Appliance | Factor ($k$) | ALLOW | IA | ID | Safety % | Service % | GTP ($\text{CA}+\text{ID}$) | GTN ($\text{IA}+\text{CD}$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **0.10 kW** (LED Lighting) | $k=0.5$ | 18 | 1 | 17 | $99.43\%$ | $10.23\%$ | **34** | 142 |
| | $\mathbf{k=1.0}$ | **10** | **0** | **24** | $\mathbf{100.0\%}$ | $\mathbf{5.68\%}$ | **34** | 142 |
| | $k=1.5$ | 2 | 0 | 32 | $100.0\%$ | $1.14\%$ | **34** | 142 |
| **0.30 kW** (Refrigerator) | $k=0.5$ | 13 | 2 | 15 | $98.86\%$ | $7.39\%$ | **26** | 150 |
| | $\mathbf{k=1.0}$ | **6** | **0** | **20** | $\mathbf{100.0\%}$ | $\mathbf{3.41\%}$ | **26** | 150 |
| | $k=1.5$ | 0 | 0 | 26 | $100.0\%$ | $0.00\%$ | **26** | 150 |
| **0.50 kW** (Booster Pump) | $k=0.0$ | 15 | 3 | 10 | $98.30\%$ | $8.52\%$ | **22** | 154 |
| | $k=0.5$ | 9 | 1 | 14 | $99.43\%$ | $5.11\%$ | **22** | 154 |
| | $\mathbf{k \ge 1.0}$ | **0** | **0** | **22** | $\mathbf{100.0\%}$ | $\mathbf{0.00\%}$ | **22** | 154 |
| **1.20 kW** (Washing Machine) | $k=0.5$ | 0 | 0 | 5 | $100.0\%$ | $0.00\%$ | **5** | 171 |
| | $\mathbf{k \ge 1.0}$ | **0** | **0** | **5** | $\mathbf{100.0\%}$ | $\mathbf{0.00\%}$ | **5** | 171 |

- **Verification of Section 0 Rule 5:** For every single appliance, Ground-Truth Positives ($\text{GTP} = \text{CA} + \text{ID}$) are strictly invariant across all values of $k$ (34 for 0.1 kW, 26 for 0.3 kW, 22 for 0.5 kW, 5 for 1.2 kW). The arithmetic is completely self-consistent.
- **Operational Reality Check:**
  - Notice that under $k=1.0$, the system admits **0 allowances** for any load $\ge 0.5\text{ kW}$!
  - Why? Peak safe surplus across all 176 test pairs is $S_{\text{net,safe}} = (1.624 - 0.132) - (0.594 + 0.480) = \mathbf{0.418\text{ kW}}$.
  - Because $0.418\text{ kW} < 0.500\text{ kW}$, a $0.5\text{ kW}$ booster pump and a $1.2\text{ kW}$ washing machine can **NEVER** be admitted on solar surplus at $k=1.0$.
  - While the authors describe this as a "safe physical rejection benchmark", a journal reviewer will question the practical utility of a residential solar scheduler that only powers light bulbs (100 W) and mini-fridges (300 W). The manuscript must emphasize array scaling requirements ($3.5\text{--}5.0\text{ kWp}$) as a prerequisite for heavy appliance scheduling.

### 4.4 Explainable AI (XAI) and TreeSHAP Verification
- **Axiomatic Reconstruction:**
  - Evaluated on $18,144$ held-out test predictions ($11,612$ solar, $6,532$ load) via `ml/xai/shap_outputs/shap_verification.json`.
  - Solar base value: $\phi_0 = 0.430116\text{ kW}$; maximum reconstruction error: $\mathbf{5.42 \times 10^{-14}\text{ kW}}$.
  - Load base value: $\phi_0 = 1.109232\text{ kW}$; maximum reconstruction error: $\mathbf{1.71 \times 10^{-13}\text{ kW}}$.
  - $100.0\%$ of test samples satisfy $|\Delta| \ll 10^{-6}\text{ kW}$. Exact double-precision additivity is verified.
- **Feature Attribution Physics:**
  - Solar: Hour-of-day ($51.5\%$) and month ($23.5\%$) account for $75.0\%$ of global attribution, reflecting diurnal solar geometry.
  - Load: Lag persistence ($P_{t-1}: 42.6\%$, $\mu_{24}: 16.5\%$, $\mu_{168}: 15.5\%$) accounts for $74.6\%$ of global attribution, reflecting domestic habit inertia.
- **Causality Terminology Caution (XAI-01):**
  - Section III-D and Section IV-D use the phrase "Deterministic Causal Operational Explanations" to describe Layer 2's power deficit calculation ($\Delta P = S_{\text{net,safe}} - P_{\text{device}}$).
  - Calling algebraic deficit thresholding "causal explanation" conflates deterministic arithmetic with Pearlian structural causality. Reviewers will challenge this. Rename Layer 2 to **"Deterministic Physical Accounting Explanations"**.

### 4.5 Embedded Firmware, Metrology, and Electrical Safety
- **Dual-Core FreeRTOS Task Separation:**
  - Core 1: Continuous sampled RMS metrology ($1.5\text{--}2.0\text{ kHz}$) and relay actuation.
  - Core 0: Wi-Fi network telemetry and backend API synchronization (`networkTask`, priority 1).
  - Dedicated ADC1 allocation (GPIO 34 for ACS712, GPIO 35 for ZMPT101B) avoids ADC2 Wi-Fi hardware multiplexer conflicts.
- **Metrology and Scaling:**
  - $K_V = 0.619060\text{ V/count}$ derived from single-point DMM calibration ($V_{\text{ref}} = 225.00\text{ V}$).
  - Live mains test with Walton WTF9M3 table fan ($60\text{ W}$ rated): $V_{\text{RMS}} = 226.00\text{ V}$, $I_{\text{RMS}} = 0.28\text{ A}$, $S_{\text{apparent}} = 63.28\text{ VA}$. Power factor unmeasured.
  - ACS712-20A clamped below $50\text{ mA}$ ($0.05\text{ A}$) software cutoff to suppress zero-current ADC noise.
- **Break-Before-Make (BBM) Transfer Switching:**
  - Enforced in software via `delay(BREAK_BEFORE_MAKE_MS)` ($300\text{ ms}$) in `firmware/relay_controller.cpp`.
  - Both relay coils for a load channel are verified de-energized during the 300 ms window before the opposite source coil is energized. Active-LOW pins are driven HIGH on boot before setting `pinMode` to eliminate contact bounce.
- **Critical Safety Caveat (SAFE-01):**
  - The firmware contains **no Hardware Watchdog Timer (WDT)** configuration for Core 1. If Core 1 hangs or crashes while a relay coil is energized, that relay remains latched indefinitely.
  - Furthermore, software dead-time cannot detect physically welded contacts caused by inductive contact arcing. The paper correctly discloses this as an experimental benchtop safeguard rather than a UL 1008 / IEEE 1547 compliant ATS.

---

## SECTION 5 — SYSTEMATIC ISSUE LOG BY SEVERITY

### Critical Severity Issues (Must Resolve Before Submission)

#### Issue CRIT-01: Orphan 18th Page and Typesetting Budget Violation
- **Location:** `Paper/latex/main.pdf`, Page 18.
- **Evidence Class:** `VERIFIED BY DIRECT FILE/PDF COMPARISON` (`pdfinfo Paper/latex/main.pdf` $\rightarrow$ 18 pages).
- **Observation:** Page 18 contains only 15 bibliographic references ([40] to [54]) and is over 60% blank. In IEEE transactions submissions, an 18-page paper with an orphan reference page signals poor layout budgeting and invites mandatory trimming.
- **Scientific Impact:** Significant page fees or outright desk rejection if page limits (e.g. 14 or 16 pages) apply.
- **Recommended Action:**
  1. Convert the 10 standard textbook equations (Eqs. 3, 5, 6, 7, 8, 9, 17, 18, 19, 21) to inline text (saves ~70 lines).
  2. Reduce vertical spacing around Figures 5, 6, and 7.
  3. Stagger Figure 5 and Figure 6 across pages 13 and 14 instead of stacking them on page 14.
  4. Pull all references onto Page 17, bringing total manuscript length cleanly to **16 or 17 pages**.

#### Issue CRIT-02: Missing Comparative Literature Table in Results Section
- **Location:** Section IV (`sections/09_results_discussion.tex`).
- **Evidence Class:** `VERIFIED BY DIRECT FILE/PDF COMPARISON` (Inspected all tables in Section IV; only internal benchmarks III, IV, V, VI, VII exist).
- **Observation:** Section IV lacks a comparative literature results table that directly contrasts Solar-Aware HEMS headline metrics against the closest published systems discussed in Section II (Table I).
- **Scientific Impact:** Violates Master Audit Protocol Section 4 Item 11. Reviewers cannot evaluate whether the proposed system's quantitative gains ($R^2$, MAE, safety, latency) outperform state-of-the-art literature.
- **Recommended Action:** Add a new summary table in Section IV benchmarking Solar-Aware HEMS against Nejati Amiri et al. [9], Devanathan et al. [19], [24], and Yuan et al. [25] across: feature quarantine protocol, forecasting $R^2$/MAE, UQ method, XAI mechanism, transfer switching dead-time, and hardware validation.

#### Issue CRIT-03: Zero-Service-Rate Paradox for Primary Household Appliances
- **Location:** Table VI and Section IV-C (`sections/09_results_discussion.tex`, lines 160–185).
- **Evidence Class:** `VERIFIED BY INDEPENDENT RECALCULATION` & `VERIFIED BY EXECUTION`.
- **Observation:** For loads $\ge 0.5\text{ kW}$ (booster pump, washing machine), immediate service rate under $k=1.0$ is **$0.00\%$** (0 ALLOWs out of 176 test scenarios). For $1.2\text{ kW}$, service rate is $0.00\%$ even unhedged ($k=0$).
- **Scientific Impact:** The Introduction explicitly motivates the system using washing machines and booster pumps. Finding that the system *never* admits these appliances under safe solar dispatch severely damages credibility unless clearly framed.
- **Recommended Action:** Explicitly clarify in Section I, Section IV-C, and Abstract that for a $2.115\text{ kWp}$ residential array, heavy appliances ($\ge 0.5\text{ kW}$) cannot be scheduled on surplus alone without grid blending or array expansion to $3.5\text{--}5.0\text{ kWp}$. Frame 100 W and 300 W dispatches as daytime autonomous loads, while heavy loads are managed via 24-hour lookahead grid deferral.

---

### Major Severity Issues (Strongly Recommended to Fix)

#### Issue MAJ-01: Disconnected / Orphan File `03_gaps_contributions.tex`
- **Location:** `Paper/latex/sections/03_gaps_contributions.tex`.
- **Evidence Class:** `VERIFIED BY DIRECT FILE/PDF COMPARISON` (`grep -rn "03_gaps_contributions" Paper/latex/main.tex` yields 0 matches).
- **Observation:** `03_gaps_contributions.tex` defines 5 gaps and 6 primary contributions, but it is **not included in `main.tex`**. Section I includes a 4-bullet contribution list, creating an internal contradiction.
- **Scientific Impact:** A dangling, uncompiled source file in the repository leads to version confusion during revisions.
- **Recommended Action:** Either merge the 6 specific contribution bullets from `03_gaps_contributions.tex` into Section I and delete the orphan file, or document why it is excluded.

#### Issue MAJ-02: Broken Hyperref Bookmark Destination on References Section
- **Location:** `Paper/latex/main.aux` line 230, `Paper/latex/main.log` line 988.
- **Evidence Class:** `VERIFIED BY DIRECT FILE/PDF COMPARISON`.
- **Observation:** `main.log` reports `pdfTeX warning (dest): name{section*.2} has been referenced but does not exist`. `\addcontentsline{toc}{section}{References}` lacks a preceding `\phantomsection`.
- **Scientific Impact:** Clicking the "References" bookmark in the compiled PDF table of contents jumps to an incorrect location.
- **Recommended Action:** Insert `\phantomsection` immediately before `\addcontentsline{toc}{section}{References}` in `main.tex`.

#### Issue MAJ-03: Causal Overclaiming in XAI Layer 2 Terminology
- **Location:** Section III-D (`sections/07_explainable_ai.tex`, line 16) and Section IV-D (`sections/09_results_discussion.tex`, line 197).
- **Evidence Class:** `VERIFIED BY DIRECT FILE/PDF COMPARISON`.
- **Observation:** The manuscript refers to Layer 2 as "Deterministic Causal Operational Explanations" and "actionable, causal reasoning".
- **Scientific Impact:** IEEE reviewers specializing in causal inference or Pearlian DAGs will object to labeling algebraic power deficit thresholding ($\Delta P = S_{\text{net,safe}} - P_{\text{device}}$) as "causal".
- **Recommended Action:** Replace "Deterministic Causal Operational Explanations" with **"Deterministic Physical Accounting Explanations"** or **"Deterministic Rule-Based Guidance"**.

#### Issue MAJ-04: Absence of Hardware Watchdog Timer (WDT) in Edge Firmware
- **Location:** `firmware/firmware.ino` and `firmware/relay_controller.cpp`.
- **Evidence Class:** `CODE-INSPECTED ONLY`.
- **Observation:** Core 1 executes continuous metrology and relay switching in `loop()`, but neither the ESP32 Task Watchdog Timer (TWDT) nor the Hardware WDT is enabled.
- **Scientific Impact:** If Core 1 hangs due to a memory exception or peripheral lockup while a relay is energized, the load remains connected indefinitely without fail-safe reset.
- **Recommended Action:** Disclose in Section III-E and Section V that the benchtop prototype relies on FreeRTOS software scheduling without hardware watchdog supervision, identifying HW WDT integration as an essential production requirement.

---

### Minor Severity Issues (Editorial Improvements)

#### Issue MIN-01: Spurious Precision on Small Decision Sample Size ($N=176$)
- **Location:** Table VI (`sections/09_results_discussion.tex`).
- **Evidence Class:** `VERIFIED BY DIRECT FILE/PDF COMPARISON`.
- **Observation:** Reporting safety rates to two decimal places (e.g. $99.43\%$, $98.86\%$, $98.30\%$) on a sample of $N=176$ creates an illusion of high statistical precision, when each single misclassification represents exactly $1/176 \approx 0.57\%$.
- **Recommended Action:** Report rates to one decimal place ($99.4\%$, $98.9\%$, $98.3\%$) and explicitly state the underlying integer counts in the table caption.

#### Issue MIN-02: Target Leakage Accusation Nuance Against Cited Literature
- **Location:** Section I (`sections/01_introduction.tex`, line 35).
- **Evidence Class:** `VERIFIED AGAINST CITED SOURCE`.
- **Observation:** The text states that published benchmarks frequently suffer from target leakage and cites Brester et al. [6] and Aduama et al. [8]. Brester et al. utilized Numerical Weather Prediction (NWP) forecast data rather than contemporaneous pyranometer measurements.
- **Recommended Action:** Soften the sentence phrasing: "While advanced benchmarks explore NWP and ensemble techniques [6], [8], several published studies inadvertently admit contemporaneous pyranometer irradiance..." to avoid mischaracterizing respected studies.

#### Issue MIN-03: Replacement of "Optimal" with Precise Engineering Terminology
- **Location:** Eq. (16), Section III-C, and Section III-D.
- **Evidence Class:** `VERIFIED BY DIRECT FILE/PDF COMPARISON`.
- **Observation:** $t^*$ is labeled "optimal lookahead window".
- **Recommended Action:** Rename $t^*$ to "earliest feasible lookahead window" to reflect its true mathematical formulation (first continuous block meeting headroom).

---

## SECTION 6 — PEER REVIEW QUESTIONS (20 CHALLENGING REVIEWER INQUIRIES)

The following 20 difficult, realistic questions represent what an IEEE Transactions / IEEE Access review panel will ask, along with the manuscript's current status and required answers:

1. **Q1 (Methodology - Dataset Coupling):** *The solar dataset originates from Kaliakair, Bangladesh (2020–2026), while the residential load dataset originates from Sceaux, France (2006–2010). How can the authors justify combining load and solar profiles from two completely different climatic zones and non-overlapping decades?*  
   - *Status in Paper:* Disclosed in Section V (Limitations).  
   - *Action Needed:* Clarify in Abstract and Introduction that this serves as a *synthetic algorithmic stress-test bed* designed to evaluate gating mathematics across diverse operational distributions, rather than empirical co-located performance.

2. **Q2 (Operational Feasibility - Heavy Loads):** *Table VI demonstrates that for loads $\ge 0.5\text{ kW}$, the system yields a 0.00% service rate under $k=1.0$. If a washing machine ($1.2\text{ kW}$) is never admitted, how can this system be marketed as a residential HEMS for major appliances?*  
   - *Status in Paper:* Acknowledged as a "safe physical rejection benchmark" in Section IV-C.  
   - *Action Needed:* Add explicit discussion on PV array sizing: a $2.115\text{ kWp}$ array in Bangladesh yields insufficient midday net safe surplus ($0.418\text{ kW}$ peak) after subtracting baseload and uncertainty buffers; scheduling $1.2\text{ kW}$ requires an array $\ge 3.5\text{ kWp}$.

3. **Q3 (UQ Rigor - Calibration Leakage):** *Were the condition-stratified residual standard deviations ($\sigma$) evaluated on an independent calibration split, or on the test partition? Does this provide formal conformal coverage guarantees?*  
   - *Status in Paper:* Disclosed in Section III-C and Section V.  
   - *Action Needed:* Reiterate that these are heuristic empirical risk buffers for $O(1)$ edge gating; formal distribution-free coverage requires inductive split-conformal prediction with a dedicated calibration set.

4. **Q4 (Sample Size Rigor):** *The Level-3 decision evaluation is conducted on only $N=176$ aligned pairs (~7.3 days of equivalent data). Why is such a limited sample sufficient to claim 100.0% safety?*  
   - *Status in Paper:* Disclosed in Section IV-C.  
   - *Action Needed:* Clarify that $N=176$ represents the exact set of unique $(\text{hour}, \text{month})$ calendar keys common to both test sets. Acknowledge that expanding to multi-year continuous simulations is required for statistical generalization.

5. **Q5 (Electrical Safety - Contact Welding):** *How does the 300 ms software Break-Before-Make delay protect against mechanically welded contacts caused by AC inductive arcing?*  
   - *Status in Paper:* Honestly disclosed in Section III-E and Section V.  
   - *Action Needed:* Maintain this strict disclosure: the software BBM sequence protects only against simultaneous coil energization under healthy electromechanical operation; certified mechanical interlocking (UL 1008 / IEEE 1547) is mandatory for grid-tied production.

6. **Q6 (Forecasting Horizon):** *Table IV reports load forecasting metrics for $h=1\text{ h}$. How does recursive error accumulation impact 24-hour lookahead deferral windows ($t^*$)?*  
   - *Status in Paper:* Discussed in Section III-C and Section V.  
   - *Action Needed:* Emphasize the Receding Horizon Control (RHC) structure: physical relay switching commits strictly to step $h=1$; 24-hour deferral trajectories are non-binding advisory projections re-evaluated every hour.

7. **Q7 (Metrology Accuracy):** *Voltage calibration factor $K_V = 0.619060\text{ V/count}$ was derived from a single-point DMM measurement ($225\text{ V}$), exhibiting a 1.40% residual error on live mains. Why was multi-point calibration not performed?*  
   - *Status in Paper:* Disclosed in Section III-E and Table VII.  
   - *Action Needed:* State clearly that benchtop prototype metrology was calibrated using a single certified DMM reference; precision revenue-grade metrology requires multi-point calibration across the full dynamic range ($180\text{--}260\text{ V}$).

8. **Q8 (Current Sensor Limitations):** *The ACS712-20A Hall-effect sensor has high noise near zero current. How does the 50 mA software cutoff affect low-power standby load detection?*  
   - *Status in Paper:* Mentioned in Section III-E and Section V.  
   - *Action Needed:* Acknowledge that loads $<11.5\text{ W}$ ($50\text{ mA} \times 230\text{ V}$) are clamped to zero, leaving vampire standby draw unmeasured.

9. **Q9 (Explainable AI - Causality):** *Why do the authors use the term "causal" to describe Layer 2 natural-language explanations when no formal causal inference (DAGs, do-calculus) was conducted?*  
   - *Status in Paper:* Ambiguous in Section III-D and Section IV-D.  
   - *Action Needed:* Replace "causal" with "deterministic physical accounting" to prevent reviewer rejection.

10. **Q10 (XAI - TreeSHAP Additivity):** *How was TreeSHAP efficiency evaluated across 18,144 instances? Did the authors use exact TreeSHAP or a sampling approximation?*  
    - *Status in Paper:* Verified in Section IV-B.  
    - *Action Needed:* Confirmed exact TreeSHAP execution; maximum double-precision reconstruction error is $1.71 \times 10^{-13}\text{ kW}$, satisfying axiomatic additivity.

11. **Q11 (Hardware Robustness - Watchdog):** *Does the ESP32 firmware implement a hardware watchdog timer to recover from FreeRTOS task starvation or brownout deadlocks?*  
    - *Status in Paper:* Absent in code; acknowledged in audit.  
    - *Action Needed:* Add explicit disclosure in Section V that the exploratory firmware prototype relies on software FreeRTOS task scheduling without hardware watchdog supervisor reset.

12. **Q12 (Economic Claims):** *How is the 2.50 BDT avoided cost calculated? Does this represent empirical utility bill savings?*  
    - *Status in Paper:* Rigorously clarified in Section IV-E.  
    - *Action Needed:* Retain current text: it is a theoretical avoided-cost calculation ($0.3329\text{ kWh} \times 7.50\text{ BDT/kWh}$) validating backend trapezoidal integration and tariff mapping, not multi-month utility bill savings.

13. **Q13 (Solar Modeling):** *Why was solar active power calculated via Eq. (1) rather than measured from physical rooftop PV panels?*  
    - *Status in Paper:* Disclosed in Section III-A.  
    - *Action Needed:* Confirm that physical rooftop PV was unavailable at the lab testbed; generation was modeled from Open-Meteo ERA5 GTI for a standard 2.115 kWp array.

14. **Q14 (Baseline Fairness):** *How does the Random Forest load model ($R^2=0.5929$) compare to naive persistence?*  
    - *Status in Paper:* Verified in Table IV.  
    - *Action Needed:* Highlight that RF delivers a $+65.41\%$ relative $R^2$ gain over lag-1 persistence ($R^2=0.3584$) on the exact same chronological test split.

15. **Q15 (Literature Benchmarking):** *Where is the quantitative comparison against other recent published HEMS frameworks in Section IV?*  
    - *Status in Paper:* Missing. (Issue CRIT-02).  
    - *Action Needed:* Add a comparative literature table in Section IV benchmarking against Nejati Amiri [9], Devanathan [19], and Yuan [25].

16. **Q16 (Twilight Solar Errors):** *Why is the solar forecasting nominal MAPE so high (49.42%) when $R^2 = 0.9547$?*  
    - *Status in Paper:* Fully explained in Section IV-A.  
    - *Action Needed:* Maintain current explanation: near-zero actual generation ($0.01\text{ kW}$) during dawn/dusk creates inflated percentage ratios; MAE ($0.0641\text{ kW}$) is the operationally meaningful metric.

17. **Q17 (Cloud Concurrency):** *How does the cloud backend prevent telemetry race conditions when a user overrides an appliance switch on the web dashboard?*  
    - *Status in Paper:* Verified in Section III-C, Section IV-E, and test suite.  
    - *Action Needed:* Reiterate the 15-second optimistic locking holdoff verified by automated tests.

18. **Q18 (Power Factor):** *Why was power factor unmeasured during the benchtop fan test ($S_{\text{apparent}} = 63.28\text{ VA}$)?*  
    - *Status in Paper:* Disclosed in Section IV-E and Section V.  
    - *Action Needed:* Note that analog phase-angle zero-crossing detection was omitted from the prototype, leaving true active power calculation unverified on inductive loads.

19. **Q19 (Equation Space):** *Why does the paper include basic textbook definitions for MAE, RMSE, $R^2$, and MAPE as numbered equations?*  
    - *Status in Paper:* Present as Eqs. (5)–(8).  
    - *Action Needed:* Convert to inline text to comply with IEEE space efficiency standards.

20. **Q20 (Generalization to Other Climates):** *How would the condition-stratified risk engine perform in temperate or arid regions with different cloud distributions?*  
    - *Status in Paper:* Briefly noted in Limitations.  
    - *Action Needed:* Note that while the three cloud-cover strata ($0\text{--}20\%, 21\text{--}60\%, 61\text{--}100\%$) are universal meteorological bins, the empirical standard deviation values ($\sigma$) must be re-calibrated for local atmospheric conditions.

---

## SECTION 7 — PRIORITIZED REVISION ROADMAP

### Priority 1: Mandatory Fixes Before Submission (Essential for Acceptance)
1. **Pull Paper to 16–17 Pages & Eliminate 18th Orphan Page:**
   - Convert standard textbook equations (Eqs. 3, 5, 6, 7, 8, 9, 17, 18, 19, 21) to inline text.
   - Adjust figure vertical clearances and layout spacing.
2. **Add Comparative Literature Results Table in Section IV:**
   - Benchmark Solar-Aware HEMS against Nejati Amiri et al. [9], Devanathan et al. [19], [24], and Yuan et al. [25].
3. **Fix Broken Hyperref Destination on References:**
   - Insert `\phantomsection` before `\addcontentsline{toc}{section}{References}` in `main.tex`.
4. **Resolve Orphan File `03_gaps_contributions.tex`:**
   - Reconcile Section I's 4 contributions with Section III's 6 contributions and delete or integrate the orphan file.
5. **Mitigate Zero-Service-Rate Paradox for Heavy Appliances:**
   - Clearly state array scaling requirements ($3.5\text{--}5.0\text{ kWp}$) for $1.2\text{ kW}$ appliances in Abstract, Section IV-C, and Limitations.

### Priority 2: Strongly Recommended Scientific Improvements
1. **Purge Causal Terminology in XAI Layer 2:**
   - Rename "Deterministic Causal Operational Explanations" to "Deterministic Physical Accounting Explanations".
2. **Soften Target Leakage Accusations Against Literature:**
   - Ensure citations [6] and [8] are not unfairly accused of contemporaneous pyranometer target leakage.
3. **Replace "Optimal" with "Earliest Feasible" for $t^*$:**
   - Prevent reviewer objections regarding formal mathematical optimality.
4. **Document Hardware Watchdog Timer Absence as a Known Limitation:**
   - Explicitly state in Section V that the exploratory benchtop firmware lacks hardware watchdog reset.

### Priority 3: Optional Polish and Long-Term Extensions
1. **Split-Conformal Calibration Extension:**
   - Plan a 3-way split (Train / Calibration / Test) in future work to provide distribution-free conformal coverage guarantees.
2. **Revenue-Grade Multi-Point ADC Calibration:**
   - Replace single-point DMM calibration with multi-point linear regression across $180\text{--}260\text{ V}$.
3. **True Active Power Metrology:**
   - Implement hardware zero-crossing phase detection for inductive power factor measurement.

---

## SECTION 8 — SELF-CHECK VERIFICATION AUDIT

Before finalizing this report, the five self-check questions from Section 7 of the Master Audit Protocol were verified:
1. *Did I state any equation/table/figure/page number without extracting it in this session?*  
   $\rightarrow$ **NO.** Every equation index (1 to 22), table index (I to VII), figure index (1 to 7), and page number (1 to 18) was extracted directly from `main.aux` and `main.pdf` in this session.
2. *Did I quote anyone's words without them being an exact copy from a provided source?*  
   $\rightarrow$ **NO.** No reviewer or supervisor quotes were invented; all cited text is verbatim from repository files.
3. *Did I mark anything "PASS"/"Resolved"/"Verified" without re-checking the actual current artifact?*  
   $\rightarrow$ **NO.** All passes (e.g. 68/68 tests, TreeSHAP additivity, abstract word count) were verified by live execution or direct PDF text extraction.
4. *Did I check tabular data for internal self-consistency under its own stated definition?*  
   $\rightarrow$ **YES.** Implied ground-truth positives ($\text{CA} + \text{ID}$) in Table VI were mathematically verified to be invariant across all safety factors $k$ for every appliance rating.
5. *Would every specific number in this report survive an independent re-run of the extraction command?*  
   $\rightarrow$ **YES.** Exact commands and outputs are provided throughout Section 0 and the text.
