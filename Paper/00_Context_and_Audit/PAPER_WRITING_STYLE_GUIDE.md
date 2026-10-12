# Research Paper Writing Style Guide & IEEE Adaptation Standard

**Project Title:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework  
**Document Identity:** `Paper/00_Context_and_Audit/PAPER_WRITING_STYLE_GUIDE.md`  
**Target Format:** IEEE Two-Column Journal Article (`IEEEtran.cls`, `journal` mode)  
**Target Length:** 12–20 pages  
**Phase:** Phase 0 — Baseline Context & Audit  
**Status:** Reconciled Standard — Ready for Review & Approval  

---

## 1. Document Purpose and Four-Part Taxonomy

This style guide translates the 81-page undergraduate capstone thesis into a high-impact, publication-grade IEEE journal article. To maintain total transparency and academic integrity, every rule in this document is explicitly classified into one of four categories:

1. **[Directly Copied]:** Immutable rules, mathematical definitions, and scientific constraints transferred directly from the existing project report guidelines.
2. **[Inferred from Report]:** Conventions and structural adaptations derived from the existing thesis chapters and technical evidence.
3. **[IEEE Journal Requirements]:** Mandatory typesetting, typography, and layout rules enforced by the IEEE Transactions standard.
4. **[Decisions Requiring Approval]:** Strategic publication decisions submitted to the project supervisor / user for explicit direction.

---

## 2. Category 1: Rules Directly Copied from the Project Report

### 2.1 The 13 Immutable Scientific Guardrails
*Directly transferred from `PROJECT_MASTER_CONTEXT.md` and `ACADEMIC_CLAIM_RULES.md`, reconciled with verified repository evidence.*

1. **Load Benchmark Dataset:** UCI Individual Household Electric Power Consumption dataset recorded in Sceaux, France (2006–2010; 34,168 raw samples, 32,656 clean samples).
2. **Solar Reanalysis Dataset:** Open-Meteo historical/reanalysis dataset for Kaliakair, Gazipur, Bangladesh (2020–2026; 58,056 hourly samples).
3. **Cross-Regional Synthetic Pairing:** The load and solar datasets are not temporally or geographically co-located; their synthetic pairing (176 unique common (hour, month) scenarios) is strictly disclosed as a methodological evaluation testbed.
4. **Solar Target Leakage Remediation:** Global Tilted Irradiance (GTI) was used to construct the synthetic target power ($P_{\text{PV}}$) and is strictly excluded from predictive features.
5. **Load Target Leakage Remediation:** Contemporaneous physical metrology features (`Voltage` and `Global_intensity` [total current intensity in amperes]), contemporaneous sub-meterings (`Sub_metering_1`, `Sub_metering_2`, `Sub_metering_3`), and unshifted rolling lookahead are strictly excluded from the predictive load feature set $\mathcal{F}_{\text{load}}$. Predictive models rely exclusively on strictly causal autoregressive lags ($P_{t-1 \dots 168}$), `.shift(1)` rolling statistics, cyclical calendar features, and exogenous temperature ($T2M$). Crucially, ambient temperature ($T2M$) is legitimate exogenous weather information and is not target leakage.
6. **Chronological Splitting:** Load and solar model evaluations strictly enforce chronological time-series holdout splitting (train 80%, test 20%); random cross-validation or data shuffling is strictly prohibited.
7. **PV Physical Parameterization:** The physical solar array formulation models 5 monocrystalline panels (423 Wp each, $A = 2.42\text{ m}^2$, $\eta = 19\%$, $PR = 0.92$, total capacity 2.115 kWp).
8. **Heteroskedastic Uncertainty Quantification:** Uncertainty estimation employs empirical residual-based condition-bucketed standard deviations ($\sigma$) and asymmetric safety margins ($k\sigma$). Evaluated operating point $k=1.0$ yields 93.92% solar coverage and 81.50% solar utilization; $k=2.0$ yields 97.36% coverage and 70.13% utilization; $k=2.5$ yields 98.32% coverage and 64.75% utilization.
9. **Authoritative Decision Precedence:** Safe Surplus calculation and deterministic admission control logic remain authoritative for all appliance switching decisions.
10. **Advisory Conversational AI Boundary:** SolarMate AI (LLM assistant) operates strictly in an advisory, read-only capacity and cannot directly actuate physical relays or override safety rules.
11. **Software Break-Before-Make Delay:** Software-enforced 300 ms break-before-make delay implemented using a blocking delay(300) call. This is not a certified hardware safety interlock.
12. **Metrology Calibration Boundaries:** ZMPT101B voltage metrology has a single-point calibrated gain ($K_V = 0.619060$ V/count). ACS712-20A current sensing relies on datasheet nominal sensitivity (0.100 V/A) without independent multi-point calibration.
13. **Weather Reanalysis Characteristics:** Historical/reanalysis data (ERA5-Land) used for offline training may produce smoother irradiance patterns than live NWP inputs and therefore limits deployment-level interpretation.

### 2.2 Mathematical Foundations
*Directly transferred from `SOLAR_HEMS_ACADEMIC_WRITING_MASTER.md`.*

- **Safe Solar Estimation:**
  $$S_{\text{safe}}(t) = \max(0, \hat{S}(t) - k \times \sigma_{\text{solar}}(t))$$
- **Conservative Load Estimation:**
  $$L_{\text{safe}}(t) = \hat{L}(t) + k \times \sigma_{\text{load}}(t)$$
- **Safe Net Surplus:**
  $$P_{\text{surplus}}(t) = S_{\text{safe}}(t) - L_{\text{safe}}(t)$$
- **Deterministic Decision Logic:**
  $$\text{Decision}(t) = \begin{cases} 
  \text{ALLOW}, & \text{if } P_{\text{surplus}}(t) \ge P_{\text{appliance}} \\
  \text{DENY}, & \text{otherwise (compute optimal deferral window } t^* \text{)}
  \end{cases}$$

### 2.3 Dual XAI Decoupled Architecture
- **Model-Level (TreeSHAP):** Local feature attribution explaining why the ML model predicted a specific numerical kilowatt value.
- **System-Level (Rule Engine):** Deterministic natural language reasoning explaining why the system permitted, deferred, or denied an appliance based on physical power margins.
- *Strict Rule:* Never conflate or combine these two explanation layers into a single narrative.

### 2.4 Human-Written Academic Tone & Stylistic Prohibitions
*Directly transferred from `WRITING_STYLE_GUIDE.md`.*
- **Zero Em Dashes:** Never use em dashes (`—`). Use commas, parentheses, or separate sentences.
- **Forbidden Buzzwords:** *groundbreaking, revolutionary, cutting-edge, seamless, paradigm shift, delve into, crucial, robust and efficient, highlights the importance of, underscores*.
- **No Generic Openings:** Never begin sections with *"In recent years,"*, *"It is well known that,"*, or *"As energy demand grows."*
- **No Mechanical Transition Chains:** Never begin consecutive paragraphs with *Moreover, Furthermore, Additionally, Consequently, Overall*.
- **No Habitual Trailing Participles:** Avoid habitual trailing participial clauses (*"demonstrating..."*, *"highlighting..."*, *"reflecting..."*).

---

## 3. Category 2: Rules Inferred from the Project Report

### 3.1 Structural Condensation (Thesis $\rightarrow$ IEEE Journal)
The 81-page thesis chapters are condensed into a standard 7-section IEEE journal architecture:

| IEEE Paper Section | Corresponding Thesis Source | Target Page Allocation | Content Focus |
| :--- | :--- | :---: | :--- |
| **Section I: Introduction** | Chapter 1 (`Chapter1.tex`) | 1.5–2.0 pages | Real-world problem, point-forecast vulnerabilities, research gaps, summary of contributions, and paper roadmap. |
| **Section II: Related Work & Thematic Synthesis** | Chapter 2 (`Chapter2.tex` & Tables 2.1–2.6) | 2.0–3.0 pages | Thematic review across six pillars, condensed comparative synthesis table, and formal differentiation. |
| **Section III: System Architecture & Mathematical Modeling** | Chapter 3 (`Chapter3.tex`) | 3.0–3.5 pages | Cyber-physical pipeline, physical PV equations, lag feature formulations, condition-bucketed $k\sigma$ math, and dual XAI theory. |
| **Section IV: Edge Metrology & IoT Implementation** | Chapter 4 (`Chapter4.tex`) | 2.0–2.5 pages | ESP32 dual-core FreeRTOS tasks, 1.5–2.0 kHz discrete RMS sampling, single-point calibration, software-enforced 300 ms BBM delay, SmartProv SoftAP captive portal, and REST API telemetry. |
| **Section V: Experimental Results & Benchmarks** | Chapter 5 (`Chapter5.tex`) | 3.5–4.5 pages | Solar model comparison (Table I, $N=11,612$), load model comparison (Table II, $N=6,532$), uncertainty coverage/utilization trade-off curve ($k=0.5$ to $2.5$), TreeSHAP feature importance, and edge metrology validation. |
| **Section VI: System Discussion, Limitations & Academic Disclosures** | Chapter 6 (`Chapter6.tex` §6.2) | 1.5–2.0 pages | Transparent disclosures of cross-regional pairing, ERA5 reanalysis smoothing, target leakage remediation, hardware calibration boundaries, and advisory LLM limits. |
| **Section VII: Conclusion & Future Research** | Chapter 6 (`Chapter6.tex` §6.3) | 0.5–1.0 pages | Concrete factual summary of validated outcomes, operational guidelines, and path toward multi-site deployment. |

### 3.2 Literature Synthesis Condensation
- *Thesis Reality:* Chapter 2 contained 6 full-page tables (`table_a` through `table_f`).
- *Inferred Journal Strategy:* Condense the 6 tables into **one comprehensive full-page comparative matrix (`table*`)** that systematically contrasts our proposed Solar-Aware HEMS framework against representative benchmark studies across forecasting horizon, uncertainty quantification, explainability, physical hardware actuation, and safety interlocks.

### 3.3 Visual & Algorithmic Presentation
- Use formal algorithmic pseudo-code (`algorithm2e` package) to define the Safe Surplus calculation and multi-hour deferral scheduling logic.
- Group related time-series waveforms and SHAP plots into two-column spanning figures (`figure*`) to save vertical space while maximizing readability.

---

## 4. Category 3: IEEE Journal Formatting Requirements

### 4.1 Document Class & Typesetting Geometry
- **Class:** `\documentclass[journal,twocolumn,10pt]{IEEEtran}`
- **Typography:** Times New Roman / Computer Modern Roman, two columns, justified text, 10 pt body font size.
- **Column Gutter:** 0.17 inches (approx 4.3 mm); standard IEEE margins.
- **No Page Numbering Hardcoding:** Page numbers handled automatically by `IEEEtran`.

### 4.2 Abstract and Index Terms
- **Abstract:** Strictly single-paragraph, self-contained, 150–250 words, unreferenced, bold heading `\begin{abstract}...\end{abstract}`.
- **Index Terms:** `\begin{IEEEkeywords}...\end{IEEEkeywords}` containing 5–8 standardized terms (e.g., Home energy management systems, photovoltaic systems, uncertainty quantification, explainable artificial intelligence, Internet of Things, cyber-physical systems).

### 4.3 Section Numbering & Heading Style
- **Primary Headings (Level 1):** Roman numerals, centered, small capitals:  
  `\section{Introduction}` $\rightarrow$ **I. INTRODUCTION**
- **Secondary Headings (Level 2):** Capital letters, flush left, italicized:  
  `\subsection{Uncertainty Quantification}` $\rightarrow$ *A. Uncertainty Quantification*
- **Tertiary Headings (Level 3):** Arabic numerals, indented, italicized with run-in body text:  
  `\subsubsection{Condition Bucketing}` $\rightarrow$ *1) Condition Bucketing:* Body text follows immediately.

### 4.4 Equations & Mathematical Typesetting
- All displayed equations must be sequentially numbered: `(1)`, `(2)`, etc.
- In-line equations must fit within the 3.5-inch column width. Multi-line expressions must use `\begin{split}` or `\begin{align}`.
- Subscripts referring to words must be in roman type ($P_{\text{solar}}$, not $P_{solar}$; $\sigma_{\text{load}}$, not $\sigma_{load}$). Variables representing physical quantities remain italic ($t, k, V, I$).

### 4.5 Figures and Tables Formatting
- **Figures:**
  - Figure captions are placed **below** the figure.
  - Abbreviation rule: Use **"Fig. 1."** rather than "Figure 1."
  - Text inside figures must be legible at publication scale (minimum 8 pt font equivalent).
- **Tables:**
  - Table captions are placed **above** the table.
  - Table titles use small capitals: `TABLE I`, `TABLE II`.
  - Professional `booktabs` styling: `\toprule`, `\midrule`, `\bottomrule`. Zero vertical dividing lines.
- **Spanning Floats:** Two-column wide elements must use `figure*` or `table*`.

### 4.6 Citations and Bibliography
- IEEE standard numeric citations: `\cite{p01_nejati2026explainable}` $\rightarrow$ `[1]`.
- Bracket placement: Punctuation placed after citation (`...as reported in [2].`).
- BibTeX Style: `\bibliographystyle{IEEEtran}` using clean entries from `references/literature.bib`.

---

## 5. Category 4: Decisions Requiring User Approval

The following items represent strategic author decisions requiring your explicit confirmation before finalizing the paper blueprint:

1. **Target IEEE Journal / Venue:**
   - *Option A:* **IEEE Transactions on Smart Grid** or **IEEE Internet of Things Journal** (Premier, high impact, strict 12-page standard length).
   - *Option B:* **IEEE Access** (Open access, rapid peer review, flexible 12–20 page length, ideal for end-to-end cyber-physical systems).
   - *Option C:* **IEEE Transactions on Consumer Electronics** (Focus on residential smart appliances and human-in-the-loop control).
2. **Target Paper Page Budget:**
   - Recommended: **14–16 pages** in standard IEEE two-column format. This comfortably accommodates the comprehensive mathematical formulation, multi-model benchmark tables, XAI visual plots, and hardware testbed validation without cramped spacing or dilution.
3. **Author Order and Affiliations:**
   - Lead Student Authors: Shahriar Alom Masud, Mehedi Hasan Shohid.
   - Faculty Supervisor: Farzana Akter (Assistant Professor).
   - Affiliation: Department of Internet of Things and Robotics Engineering (IRE), University of Frontier Technology, Bangladesh (UFTB).
4. **Literature Matrix Structure:**
   - Whether to feature one consolidated master literature comparison matrix (spanning two columns, ~30 core papers) or two domain-specific tables (one for predictive/uncertainty AI and one for IoT edge hardware).
5. **Local Telemetry Role Framing:**
   - Formal confirmation to frame the local ESP32 telemetry strictly as cyber-physical testbed validation and edge metrology demonstration, while maintaining multi-year forecasting benchmarks on the UCI and Open-Meteo datasets.

---

## 6. Continuous Final Report Alignment & 18 Core Reference Domains

Throughout the entire manuscript preparation lifecycle (Phases 1 through 10), [`Project_Report/final_report/`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/final_report) serves as the primary scientific and textual reference across the following 18 critical domains:

1. **Project Motivation, Problem Statement, and Research Gap:** Residential renewable volatility, lack of risk-aware margins, black-box ML opacity, and fragile cloud-only control (`Chapter1.tex:1-50`, `Chapter2.tex`).
2. **Research Questions and Objectives:** Formal formulation of RQ1 (heteroskedastic solar/load forecasting), RQ2 (asymmetric $k\sigma$ risk quantification), RQ3 (TreeSHAP feature attributions), and RQ4 (decoupled dual-core edge IoT metrology) (`Chapter1.tex:51-120`).
3. **System Architecture and Complete Workflow:** Five-layer decoupled cyber-physical architecture: Physical Layer $\rightarrow$ Metrology/Control $\rightarrow$ Edge Network $\rightarrow$ Cloud Backend $\rightarrow$ Presentation/LLM (`Chapter3.tex:1-150`).
4. **Dataset Descriptions, Preprocessing, and Feature Engineering:** 58,056-sample Open-Meteo ERA5 solar dataset and 32,656-sample UCI Sceaux household load dataset; chronological 80/20 train/test splits (`Chapter3.tex:240-310`, `Chapter5.tex:1-100`).
5. **Solar PV Formula and Confirmed 5-Panel Array:** $P_{\text{solar}} = \text{GTI} \times 0.00211508$ modeled on 5 monocrystalline modules (2.115 kWp, $12.10\text{ m}^2$, $\eta = 0.19$, $PR = 0.92$) (`Chapter3.tex:210-220`).
6. **Target Leakage Removal Methodology:** Complete exclusion of GTI from solar feature space $\mathcal{F}_{\text{solar}}$, and purge of contemporaneous physical metrology (`Voltage`, `Global_intensity` [current intensity in amperes]), contemporaneous sub-meterings (`Sub_metering_1`, `Sub_metering_2`, `Sub_metering_3`), and unshifted rolling lookahead from load feature space $\mathcal{F}_{\text{load}}$ (`Chapter3.tex:92-115, 230-245`).
7. **Machine Learning Models and Evaluation Methodology:** Systematic benchmark comparing Random Forest, XGBoost, SVR, Linear Regression, and Decision Tree under chronological holdout (`Chapter3.tex:320-410`, `Chapter5.tex:100-160`).
8. **Forecasting Metrics and Experimental Results:** Frozen metrics on held-out test partitions: Solar RF Champion ($\text{MAE} = 0.064134\text{ kW}$, $\text{RMSE} = 0.124356\text{ kW}$, $R^2 = 0.954743$, $\text{MAPE} = 49.42\%$); Load RF Champion ($\text{MAE} = 0.3321\text{ kW}$, $\text{RMSE} = 0.4838\text{ kW}$, $R^2 = 0.5929$, $\text{MAPE} = 42.59\%$).
9. **Uncertainty Quantification and $k\sigma$ Calibration:** Empirical residual dispersions ($\sigma_{\text{solar, global}} = 0.1225\text{ kW}$, $\sigma_{\text{load, global}} = 0.4831\text{ kW}$) and condition-bucketed trade-offs across $k \in \{0.5, 1.0, 1.5, 2.0, 2.5\}$ (`Chapter4.tex:160-220`, `Chapter5.tex:360-410`).
10. **Safe Surplus Formula and Worked Numerical Example:** Asymmetric calculation $P_{\text{surplus}} = S_{\text{safe}} - L_{\text{safe}} = (\hat{S} - k\sigma_S) - (\hat{L} + k\sigma_L)$; worked 11:00 AM washing machine scenario yielding $0.425\text{ kW}$ deficit $\rightarrow$ DENY (`Chapter4.tex:220-260`, `Chapter5.tex:480-500`).
11. **Deterministic Admission and Duration-Aware Scheduling:** Strict mathematical admission logic prioritizing immediate self-consumption or computing optimal multi-hour deferral windows ($t^*$) (`Chapter4.tex:260-310`).
12. **TreeSHAP Explanations and Additivity Verification:** Feature attributions validating physical diurnal solar geometry and autoregressive load persistence; 100% additivity verification ($\epsilon < 10^{-6}\text{ kW}$) across all test samples (`Chapter4.tex:320-400`, `Chapter5.tex:170-240`).
13. **SolarMate AI Read-Only Advisory Boundary:** Conversational LLM interface strictly isolated from hardware actuation; zero relay control permissions (`Chapter4.tex:35-40`, `Chapter5.tex:480-495`).
14. **ESP32 Hardware, Metrology, Calibration, and Relay Control:** Dual-core Xtensa LX6 architecture: Core 1 dedicated to $1.5\text{--}2.0\text{ kHz}$ discrete RMS integration and relay control; Core 0 dedicated to Wi-Fi, telemetry push, and SmartProv (`Chapter4.tex:420-510`).
15. **Software-Enforced 300 ms Break-Before-Make Delay:** Strict single-owner state machine executing blocking `delay(300)` call between source switching; transparently disclosed as a software dead-time rather than a certified hardware interlock (`Chapter4.tex:510-530`, `Chapter5.tex:590-610`).
16. **SmartProv SoftAP + HTTP/DNS Captive Portal Architecture:** Zero BLE; ESP32 SoftAP web server with DNS redirection for in-browser Wi-Fi credential provisioning, persistent NVS flash storage, and dynamic memory deallocation (`delete prov`, freeing $>184\text{ KB}$ heap) (`Chapter4.tex:530-560`).
17. **Supabase, FastAPI, Dashboard, and Security Limitations:** Async REST API, PostgreSQL persistence, and disclosed prototype TLS `setInsecure()` boundary (`Chapter4.tex:560-610`).
18. **Dataset Mismatch, Reanalysis, Sensor, and Deployment Limitations:** Comprehensive academic boundary disclosures covering non-co-located datasets, reanalysis smoothing, nominal current sensor sensitivity, and single-point voltage calibration (`Chapter6.tex:50-95`).

### 6.1 Mandatory Five-Stage Claim Traceability Protocol

For every draft paragraph, table cell, and mathematical formula across all paper sections, authors and agents must enforce the following five-stage verification pipeline:

$$\boxed{\text{CLAIM}} \xrightarrow[\text{Cite repo file/line}]{\text{Step 1}} \boxed{\text{SOURCE/DATA}} \xrightarrow[\text{Algorithm/pipeline}]{\text{Step 2}} \boxed{\text{METHOD/IMPL}} \xrightarrow[\text{Empirical artifact}]{\text{Step 3}} \boxed{\text{EVIDENCE/RESULT}} \xrightarrow[\text{Manuscript draft}]{\text{Step 4}} \boxed{\text{PAPER STATEMENT}}$$

### 6.2 Precedence Hierarchy
1. **Primary Repository Evidence (Highest Priority):** Evaluated CSV artifacts, raw data headers, trained model binaries, and executed automated tests (`pytest`, unit tests).
2. **Final LaTeX Thesis (`Project_Report/final_report/`):** Primary reference for academic phrasing, narrative flow, equations, chapter structures, and literature discussions.
3. **Discrepancy Remediation:** If the final report contains a typographical error (e.g., the Jan 14 vs. Jan 27 load test date), an unverified baseline (e.g., persistence $+69.39\%$), or an outdated subsystem reference (e.g., BLE), the primary evidence takes precedence and the discrepancy must be formally documented in `FINAL_REPORT_CROSSCHECK.md`.

