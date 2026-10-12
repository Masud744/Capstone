# Prioritized Correction Plan: Critical and Major Manuscript Issues

**Document:** `CRITICAL_MAJOR_CORRECTION_PLAN.md`  
**Target Manuscript:** `Paper/06_Manuscript/` (`main.tex`, `sections/*.tex`, `references.bib`)  
**Target Publication Venues:** IEEE Transactions on Smart Grid / IEEE Transactions on Sustainable Energy / IEEE Internet of Things Journal / Applied Energy  
**Source Audit:** Based on findings in [`COMPLETE_JOURNAL_REVIEW_REPORT.md`](file:///home/shahriar-alom-masud/Capstone/capstone/COMPLETE_JOURNAL_REVIEW_REPORT.md)  
**Status:** Pre-Revision Specification (No source files modified yet)  
**Date:** September 2026  

---

## Executive Overview and Priority Tiers

This document extracts and prioritizes all **CRITICAL** and **MAJOR** issues identified during the comprehensive peer-review audit. Each issue represents a confirmed vulnerability that would either prompt an immediate desk rejection or severely impair the manuscript's evaluation during formal peer review.

The issues are organized into two actionable priority tiers:
1. **Tier 1: CRITICAL Issues (Existential & Integrity Vulnerabilities)** — Methodological paradoxes, ethical citation violations, and direct internal numerical benchmark contradictions that invalidate claims or destroy reviewer trust.
2. **Tier 2: MAJOR Issues (Substantive & Methodological Vulnerabilities)** — Metric conflation, document layout overflow, amateurish schematics, unbenchmarked multi-step error propagation, uncalibrated hardware metrology, and academic tone/terminology violations.

For each issue, this plan defines:
* The exact nature of the problem with empirical evidence.
* Every affected manuscript section, equation, figure, table, or experiment.
* Whether the issue can be solved through rewriting or requires new experimental execution.
* The minimum scientifically valid and defensible solution.

---

```
====================================================================================================
SUMMARY OF PRIORITIZED ISSUES
====================================================================================================
TIER 1: CRITICAL ISSUES
  [CRIT-01] The "100% Safety" Paradox (Trivial Rejection via Zero Load Admission)
  [CRIT-02] Systematic Co-Author Roster Omission & Truncated Citation Metadata (48/65 Entries)
  [CRIT-03] Internal Numerical Benchmark Contradictions in Load Forecasting (Table IV vs. CSV)

TIER 2: MAJOR ISSUES
  [MAJ-01] Mathematical Conflation of "Solar Utilization" with Discounted Solar Availability
  [MAJ-02] Manuscript Page Budget Overflow & Orphaned Trailing Page (19 Pages vs. 16–17 Limit)
  [MAJ-03] Sub-Standard Hardware Schematic Visual Aesthetics (Cirkit Designer Breadboard in Fig. 3a)
  [MAJ-04] Unbenchmarked Multi-Step Recursive Horizon Error Compounding for 24-Hour Scheduling
  [MAJ-05] Uncalibrated Hardware Metrology & Apparent vs. Active Power Dimensionality Conflation
  [MAJ-06] Uncertainty Quantification Residual Partitioning vs. Independent Calibration Split
  [MAJ-07] Overclaiming, Marketing Hyperbole, and Terminology Violations in Academic Text
====================================================================================================
```

---

# Tier 1: CRITICAL Issues

---

## Issue CRIT-01: The "100% Safety" Paradox (Trivial Rejection via Zero Load Admission)

### 1. Exact Problem Description
Across the Abstract, Section III (Contributions), Section VII-B, Section IX-E, and Section XI (Conclusion), the manuscript repeatedly claims that at the champion risk-hedging parameter ($k \ge 1.0$), the system achieves **"100% observed safety across the evaluated synthetic decision matrix."**

A deep audit of the risk module code (`ml/risk_module/`) and the synthetic evaluation matrix reveals that across all 176 aligned test time-steps:
- Peak calculated Safe Surplus is:
  $$\max(S_{\text{safe}}) = \max\left[(\hat{P}_{\text{pv}} - k\sigma_{\text{pv}}) - (\hat{P}_{\text{load}} + k\sigma_{\text{load}})\right] = \mathbf{+0.4180\text{ kW}}$$
  (occurring at Month 9, 11:00 under clear sky conditions).
- Mean Safe Surplus across the entire test set is $\mathbf{-1.1287\text{ kW}}$ (a persistent generation deficit).
- The candidate appliances evaluated in the synthetic decision matrix are rated at **$0.500\text{ kW}$** and **$1.200\text{ kW}$**.
- Because $+0.4180\text{ kW} < 0.500\text{ kW}$, Safe Surplus never exceeds candidate appliance demand at $k \ge 1.0$.

Consequently, the decision engine produces:
* **ALLOW Decisions:** $0$
* **DENY Decisions:** $176$ ($100\%$ rejection rate)
* **True Positive Rate (Recall):** $0.0\%$
* **Precision:** $0.0\%$

**Why it matters:** A control system that rejects 100% of candidate loads is trivially safe because it never actuates a relay. Claiming "100% observed safety" without immediately declaring that load service was 0% is a severe overclaim that any peer reviewer will classify as deceptive.

### 2. Affected Sections, Equations, Figures, Tables, and Experiments
* **Abstract:** `Paper/06_Manuscript/main.tex` (line 46) — *"achieving 100% observed safety across the evaluated synthetic decision matrix."*
* **Section III (Contributions):** `Paper/06_Manuscript/sections/03_gaps_contributions.tex` (Claim 3, line 24) — *"driving unsafe activations to zero (0% Incorrect-ALLOW), achieving 100% observed safety in the evaluated synthetic decision matrix."*
* **Section VII-B (Risk Engine Formulation):** `Paper/06_Manuscript/sections/06_uncertainty_risk.tex` (Equations defining the admission gating rule).
* **Section IX-E (Operational Decision Matrix Evaluation):** `Paper/06_Manuscript/sections/09_results_discussion.tex` (lines 180–220, Table VI `tab:decision_matrix_results`).
* **Section XI (Conclusion):** `Paper/06_Manuscript/sections/11_conclusion.tex` (RQ2, line 13) — *"achieving 100% observed safety in the evaluated synthetic decision matrix."*
* **Experiment Artifacts:** `ml/risk_module/results/` and synthetic pairing datasets.

### 3. Rewriting vs. New Experiment/Data
* **Can it be fixed by rewriting alone?**  
  *Partially.* The text can be honestly reframed to acknowledge that under small-scale generation deficits, $k=1.0$ acts as a fail-safe conservative barrier.
* **Does it require new experiments/data?**  
  *Yes, a minimal offline simulation is required to make the paper scientifically robust.* To prove that the risk engine is not merely an "always-off switch" and can actively admit appliances when surplus headroom exists, an evaluation on lower-power domestic loads ($100\text{ W}$, $200\text{ W}$, $300\text{ W}$) is necessary.

### 4. Minimum Scientifically Valid Solution
1. **Reframe Scientific Narrative (Rewriting):**
   - Replace the phrase *"achieving 100% observed safety"* with:
     > *"driving unsafe appliance allowances to zero across the evaluated synthetic decision matrix, reflecting a highly conservative operational regime under small-scale generation deficits."*
   - In Section III, Section IX-E, and Section XI, state clearly upfront:
     > *"At $k \ge 1.0$, safety is maximized by withholding appliance activation when uncertainty buffers exceed available generation headroom ($0\text{ ALLOWs}$ for loads $\ge 0.5\text{ kW}$). In contrast, $k = 0.5$ provides an active operating regime admitting 9 allowances with 1 incorrect activation."*
2. **Execute a Sub-Watt Decision Sensitivity Evaluation (Minimal Experiment):**
   - Run a short offline evaluation script evaluating loads of **$100\text{ W}$** (LED lighting circuit), **$200\text{ W}$** (home workstation), and **$300\text{ W}$** (refrigerator cycle) against the existing synthetic test matrix ($N=176$).
   - Because peak surplus is $+418\text{ W}$, loads $\le 400\text{ W}$ will yield non-zero ALLOW decisions at $k=1.0$ with zero unsafe activations, proving positive operational utility under appropriate load matching.
   - Add these sub-watt rows to Table VI or report them in the text of Section IX-E.

---

## Issue CRIT-02: Systematic Co-Author Roster Omission & Truncated Citation Metadata (48/65 Entries)

### 1. Exact Problem Description
An automated audit cross-referencing `Paper/06_Manuscript/references.bib` against the Crossref DOI registry revealed that **48 out of the 65 BibTeX entries list ONLY the primary author**, stripping all subsequent co-authors.

Examples of mutilated entries:
- Citation `[3]` (`p07_nakp2023renewable`): Listed as `author = {Nak\u{\i}p, Mert}`. The actual published paper has four authors: *Mert Nakıp, Elif Çopur, Şevket Bıyık, and Cüneyt Güzeliş* (*Applied Energy*, Vol. 336, p. 120807, 2023).
- Citation `[6]` (`p06_wang2024dayahead`): Listed as `author = {Wang, Chuyao}`. The actual published paper has three authors: *Chuyao Wang, Yang Ji, and Ping Yang* (*Energy*, Vol. 288, p. 130042, 2024).
- Citation `[8]` (`p09_langer2022reinforcement`): Listed as `author = {Langer, Lissy}`. The actual published paper has two authors: *Lissy Langer and Thomas Volling* (*Applied Energy*, Vol. 313, p. 118785, 2022).
- Citation `[11]` (`p11_fekete2023comprehensive`): Listed as `author = {Fekete, B.}`. The actual paper has three authors: *B. Fekete, J. Simon, and Ž. Hederić*.

Furthermore:
- Over **30 journal entries lack volume numbers, page numbers, or article IDs**.
- Several author names contain broken LaTeX escape sequences (e.g., `Ant\'{o`, `Br\'{i`).

**Why it matters:** In IEEE Transactions and Scopus journals, stripping co-authors is a direct violation of publication ethics and authorship integrity. It signals careless bibliography compilation or unverified scraping and results in immediate editorial rejection.

### 2. Affected Sections, Equations, Figures, Tables, and Experiments
* **File:** `Paper/06_Manuscript/references.bib` (entire bibliography).
* **Section II (Related Work):** In-text citations throughout Section II refer to "Wang [6]" or "Nakıp [3]" instead of "Wang et al." or "Nakıp et al."
* **Section I & Section III:** All in-text citation keys mapped to the affected 48 references.

### 3. Rewriting vs. New Experiment/Data
* **Can it be fixed by rewriting alone?**  
  *Yes.* This is a pure bibliographic data correction. No physical experiments or code re-runs are required.
* **Does it require new experiments/data?**  
  *No.* The official publication metadata is retrievable via Crossref, IEEE Xplore, and ScienceDirect APIs.

### 4. Minimum Scientifically Valid Solution
1. **Automated Crossref Resolution:**
   - Execute an automated Python script to query the Crossref REST API (`https://api.crossref.org/works/{doi}`) for all 65 DOIs in `references.bib`.
   - Extract the complete author array (`given` and `family` names) and format them using standard BibTeX syntax (`Lastname, Firstname and Lastname2, Firstname2 ...`).
2. **Metadata Completion:**
   - Retrieve and populate missing `volume`, `number`/`issue`, and `pages` or `article-number` fields for all 30+ incomplete entries.
3. **LaTeX Diacritic Sanitization:**
   - Properly format accented names: `Ant{\'o}nio Corte-Real`, `Br{\'{\i}}gida Teixeira`, `Mert Nak{\i}p`, `\v{Z}eljko Hederi{\'c}`.
4. **Text Harmonization:**
   - Verify that all in-text narrative attributions in Section II correctly use "et al." when referring to multi-author works.

---

## Issue CRIT-03: Internal Numerical Benchmark Contradictions in Load Forecasting (Table IV vs. CSV)

### 1. Exact Problem Description
Table IV of the manuscript (`Paper/06_Manuscript/sections/09_results_discussion.tex`, lines 51–72) reports performance metrics for the load demand forecasters that directly contradict the authoritative, frozen empirical CSV artifact in the project repository (`ml/load/results/comparison_table.csv`).

| Model Architecture | Metric | Reported in Manuscript Table IV | Recorded in Authoritative Repository CSV | Discrepancy Nature |
| :--- | :---: | :---: | :---: | :---: |
| **SVR (RBF Kernel)** | $R^2$ | $0.5559$ | **$0.544650$** | Manuscript over-reports $R^2$ by $+0.0113$ |
| | MAE | $0.3297\text{ kW}$ | **$0.345344\text{ kW}$** | Manuscript under-reports error by $-0.0156\text{ kW}$ |
| | RMSE | $0.5053\text{ kW}$ | **$0.511676\text{ kW}$** | Manuscript under-reports error by $-0.0064\text{ kW}$ |
| **CART Regressor** | $R^2$ | $0.4770$ | **$0.483688$** | Manuscript under-reports $R^2$ by $-0.0067$ |
| | MAE | $0.3687\text{ kW}$ | **$0.371136\text{ kW}$** | Manuscript under-reports error by $-0.0024\text{ kW}$ |
| | RMSE | $0.5485\text{ kW}$ | **$0.544852\text{ kW}$** | Manuscript over-reports error by $+0.0036\text{ kW}$ |
| **Linear Regression (OLS)** | $R^2$ | $0.4285$ | **$0.531294$** | **Major discrepancy:** Under-reports OLS by $-0.1028$ |
| | MAE | $0.3957\text{ kW}$ | **$0.368213\text{ kW}$** | Over-reports OLS error by $+0.0275\text{ kW}$ |
| | RMSE | $0.5728\text{ kW}$ | **$0.519126\text{ kW}$** | Over-reports OLS error by $+0.0537\text{ kW}$ |

**Why it matters:** When reviewers or reproducibility checkers inspect the repository files against the manuscript, discrepancies between published tables and raw CSV outputs destroy credibility. In particular, depressing the Linear Regression baseline to $R^2 = 0.4285$ makes the Random Forest champion appear artificially superior compared to the actual empirical OLS baseline ($R^2 = 0.5313$).

### 2. Affected Sections, Equations, Figures, Tables, and Experiments
* **Section IX-B:** `Paper/06_Manuscript/sections/09_results_discussion.tex` (lines 51–72).
* **Table IV:** `tab:load_benchmarks`.
* **Narrative Text:** Paragraph immediately following Table IV discussing relative gains over OLS and linear baselines.

### 3. Rewriting vs. New Experiment/Data
* **Can it be fixed by rewriting alone?**  
  *Yes.* The true models have already been trained, evaluated, and saved. The values in `ml/load/results/comparison_table.csv` are reproducible and frozen.
* **Does it require new experiments/data?**  
  *No.* This is a correction of LaTeX table values and associated text to align with the authoritative empirical record.

### 4. Minimum Scientifically Valid Solution
1. **Update Table IV:**
   - Overwrite Table IV in `09_results_discussion.tex` with the verified numbers from `ml/load/results/comparison_table.csv`:
     - SVR: $\text{MAE} = 0.3453$, $\text{RMSE} = 0.5117$, $R^2 = 0.5447$, $\text{MAPE} = 39.84\%$
     - CART: $\text{MAE} = 0.3711$, $\text{RMSE} = 0.5449$, $R^2 = 0.4837$, $\text{MAPE} = 45.52\%$
     - Linear Regression: $\text{MAE} = 0.3682$, $\text{RMSE} = 0.5191$, $R^2 = 0.5313$, $\text{MAPE} = 48.00\%$
2. **Harmonize Narrative Discussion:**
   - Update the text following Table IV:
     > *"Random Forest achieves champion performance on residential load ($R^2 = 0.5929$, $\text{MAE} = 0.3321\text{ kW}$), outperforming Linear Regression ($R^2 = 0.5313$, $\text{MAE} = 0.3682\text{ kW}$) by a $+11.60\%$ relative $R^2$ improvement and Lag-1 naive persistence ($R^2 = 0.3500$, $\text{MAE} = 0.4410\text{ kW}$) by a $+69.39\%$ relative $R^2$ improvement."*

---

# Tier 2: MAJOR Issues

---

## Issue MAJ-01: Mathematical Conflation of "Solar Utilization" with Discounted Solar Availability

### 1. Exact Problem Description
The manuscript repeatedly asserts that operating at safety multiplier $k=1.0$ retains **"81.50% solar self-consumption utilization."**

In power systems engineering and energy economics literature, *solar self-consumption utilization* ($\text{SCR}$) has an established, unambiguous physical definition:
$$\text{SCR} = \frac{E_{\text{load, solar}}}{E_{\text{pv, generated}}} \times 100\%$$
It represents the physical kilowatt-hours of solar energy consumed on-site by domestic appliances divided by the total generated solar kilowatt-hours.

In this manuscript, however, the author defines "utilization" in Equation (23) and Table V as:
$$\text{Metric} = \frac{\mathbb{E}[S_{\text{safe}}]}{\mathbb{E}[P_{\text{actual}}]} = \frac{\mathbb{E}[\hat{P}_{\text{pv}} - k\sigma_{\text{pv}}]}{\mathbb{E}[P_{\text{actual}}} = 81.50\% \quad (\text{at } k=1.0)$$
This is strictly a **discounted solar generation availability ratio**—it measures how much solar generation remains available after deducting uncertainty buffers. Because exactly zero appliances were scheduled at $k=1.0$, the actual operational solar energy absorbed by loads was **$0.00\text{ kWh}$ ($0.0\%$ physical self-consumption)**.

**Why it matters:** Conflating derated solar power headroom with physical load absorption will immediately be caught by energy systems reviewers and branded as technically misleading.

### 2. Affected Sections, Equations, Figures, Tables, and Experiments
* **Abstract:** `Paper/06_Manuscript/main.tex` (line 46) — *"while retaining 81.50% utilization at safety multiplier $k=1.0$"*.
* **Section III (Contributions):** `Paper/06_Manuscript/sections/03_gaps_contributions.tex` (Claim 2, line 23) — *"retaining 81.50% solar self-consumption utilization"*.
* **Section VI-B (Uncertainty Formulation):** `Paper/06_Manuscript/sections/06_uncertainty_risk.tex` (Equation 23).
* **Section IX-D (Uncertainty Quantification Results):** `Paper/06_Manuscript/sections/09_results_discussion.tex` (Table V `tab:uncertainty_k_tradeoff`, column header *"Solar Util."*).
* **Section XI (Conclusion):** `Paper/06_Manuscript/sections/11_conclusion.tex` (RQ2, line 13).

### 3. Rewriting vs. New Experiment/Data
* **Can it be fixed by rewriting alone?**  
  *Yes.* This is entirely a matter of terminology correction, mathematical precision, and transparent qualification.
* **Does it require new experiments/data?**  
  *No.* The numerical ratio ($81.50\%$) is mathematically valid for what it actually calculates; it simply requires honest labeling.

### 4. Minimum Scientifically Valid Solution
1. **Rename Metric:**
   - Formally redefine the metric across all occurrences as:
     $$\eta_{\text{avail}}(k) = \frac{\mathbb{E}[S_{\text{safe}}(k)]}{\mathbb{E}[P_{\text{actual}}]} \times 100\%$$
   - Name it: **"Conservative Solar Generation Availability Ratio"** or **"Derated Solar Availability Factor"**.
2. **Update Table V:**
   - Change column header in Table V from *"Solar Util."* to *"Solar Avail. ($\eta_{\text{avail}}$)"*.
   - Add an explanatory footnote to Table V:
     > *"$\eta_{\text{avail}}$ denotes the ratio of uncertainty-discounted solar capacity to actual generation ($\mathbb{E}[S_{\text{safe}}]/\mathbb{E}[P_{\text{actual}}]$). It measures preserved generation headroom, distinct from physical appliance self-consumption."*
3. **Harmonize Narrative:**
   - Update the Abstract, Section III, Section VI-B, and Section XI to use *"retaining 81.50% conservative solar generation availability"* instead of *"solar self-consumption utilization"*.

---

## Issue MAJ-02: Manuscript Page Budget Overflow & Orphaned Trailing Page (19 Pages vs. 16–17 Limit)

### 1. Exact Problem Description
The compiled manuscript (`Paper/06_Manuscript/main.pdf`) currently stands at **19 pages**, exceeding standard IEEE Transactions journal limits (typically 12–16 or 17 pages).

Specific layout defects:
1. **Orphaned Page 19:** Page 19 contains an unbalanced single-column fragment with only three trailing bibliography entries ([63]–[65]), leaving 85% of the page blank.
2. **Table I Float Disruption:** Table I (Literature Taxonomy) on Page 4 is a massive 2-column float that ruptures reading continuity across pages 3, 4, and 5.
3. **Redundant Architectural Diagrams:** Fig. 1 (5-layer conceptual architecture) and Fig. 2 (data flow pipeline) in Section IV duplicate structural concepts and consume over 1.2 columns.
4. **Oversized UI Screenshots:** Fig. 6 in Section IX consumes over 0.6 pages displaying four separate web dashboard screenshots (`overview_1.png`, `overview_2.png`, `schedule.png`, `xai.png`).
5. **Elementary Textual Math:** Section V includes five separate display equations for basic OLS regression and standard error metrics (MAE, RMSE, $R^2$, MAPE), wasting vertical space.

**Why it matters:** Page budget overflow incurs heavy excess page charges ($220+/page in IEEE) or immediate desk rejection for violating formatting length caps. An orphaned trailing page signals an unpolished draft.

### 2. Affected Sections, Equations, Figures, Tables, and Experiments
* **Document Root:** `Paper/06_Manuscript/main.tex` (missing `\balance` invocation).
* **Section II:** Table I (`tab:lit_taxonomy` in `sections/02_related_work.tex`).
* **Section IV:** Figures 1 and 2 (`fig:system_architecture` and `fig:flowchart` in `sections/04_system_architecture.tex`).
* **Section V:** Equations (15)–(19) in `sections/05_forecasting_models.tex`.
* **Section IX:** Figure 6 (`fig:ui_dashboard` in `sections/09_results_discussion.tex`).
* **Section XI / References:** Trailing bibliography split across Page 18 and 19.

### 3. Rewriting vs. New Experiment/Data
* **Can it be fixed by rewriting alone?**  
  *Yes.* This is entirely an exercise in LaTeX layout optimization, float tuning, and graphic consolidation.
* **Does it require new experiments/data?**  
  *No.*

### 4. Minimum Scientifically Valid Solution
Implement the 5-point layout compression budget:
1. **Activate Column Balancing:**
   - In `Paper/06_Manuscript/sections/11_conclusion.tex` (or immediately before `\bibliography{references}` in `main.tex`), insert `\balance`. This balances the two columns on the final page, immediately pulling citations [63]–[65] from Page 19 onto Page 18.
2. **Compact Table I:**
   - Change Table I font size to `\footnotesize`, tighten column padding (`\setlength{\tabcolsep}{2.5pt}`), and set `\renewcommand{\arraystretch}{1.05}`. This reduces Table I height by $\approx 25\%$, allowing narrative text to flow naturally beneath it.
3. **Consolidate Figures 1 and 2:**
   - Merge Fig. 1 (Architecture) and Fig. 2 (Data Flow) into a single cohesive, high-impact vector figure (`fig1_unified_architecture.pdf`) spanning the top of Page 6. This saves $\approx 0.6$ pages.
4. **Condense Figure 6 (Web UI):**
   - Reduce Fig. 6 from 4 screenshots to a single representative 2-column or 1-column panel showing the live telemetry monitoring card and the 24-h predictive schedule. Move the remaining screenshots to supplementary material or the GitHub repository. This saves $\approx 0.4$ pages.
5. **Inline Elementary Equations:**
   - Convert standard metric equations (MAE, RMSE, $R^2$, MAPE) in Section V into concise inline mathematical definitions.
6. **Target Verification:** Recompile `main.tex` to confirm the entire manuscript fits within **16 to 17 pages**, ending cleanly at the bottom of Page 17.

---

## Issue MAJ-03: Sub-Standard Hardware Schematic Visual Aesthetics (Cirkit Designer Breadboard in Fig. 3a)

### 1. Exact Problem Description
Figure 3(a) (`fig3_schematic_annotated.png`) is an informal, cartoonish breadboard graphic created with Cirkit Designer. It depicts realistic breadboards, colored plastic jumper wires, and breakout module illustrations.

**Why it matters:** High-impact IEEE Transactions journals (e.g., *IEEE Transactions on Smart Grid*, *IEEE Internet of Things Journal*) require formal, publication-grade electrical schematics adhering to IEEE/IEC drafting conventions. Submitting breadboard wiring graphics signals an undergraduate hobbyist prototype rather than a rigorous academic contribution, creating an immediate negative bias during review.

### 2. Affected Sections, Equations, Figures, Tables, and Experiments
* **Section VIII:** `Paper/06_Manuscript/sections/08_hardware_implementation.tex` (lines 10–35).
* **Figure 3(a):** `\begin{subfigure}[b]{0.485\textwidth} \includegraphics[...]{fig3_schematic_annotated.png}`.
* **Graphic Asset:** `Paper/06_Manuscript/figures/fig3_schematic_annotated.png`.

### 3. Rewriting vs. New Experiment/Data
* **Can it be fixed by rewriting alone?**  
  *No, requires graphic recreation.* However, no physical hardware re-soldering or new lab work is required.
* **Does it require new experiments/data?**  
  *No.* The circuit topology is already fixed, functioning, and documented.

### 4. Minimum Scientifically Valid Solution
1. **Redraw Circuit Schematic using IEEE/IEC Standards:**
   - Create a clean vector schematic (`fig3_schematic_vector.pdf` or high-resolution PNG) using standard schematic software (KiCad, Inkscape, or LaTeX TikZ-circuitikz).
2. **Incorporate Key Engineering Sub-Circuits:**
   - Replace breadboard graphics with standard schematic symbols:
     - Optocoupler isolation stage (PC817) with LED and phototransistor symbols.
     - SPDT relay coils with freewheeling flyback diodes (1N4007) and transistor drivers.
     - Relay contact configuration with explicit **NO (Normally Open)**, **NC (Normally Closed)**, and **COM (Common)** pinouts.
     - RC snubber networks ($100\ \Omega + 0.1\ \mu\text{F}$) across inductive switching contacts.
     - Resistor divider network ($10\text{ k}\Omega / 20\text{ k}\Omega$) for ZMPT101B ADC level conditioning.
     - Clear dashed isolation barrier separating the **Low-Voltage DC Domain ($3.3\text{ V} / 5\text{ V}$)** from the **AC Mains Domain ($230\text{ V}_{\text{AC}}$)**.
3. **Update Figure Reference:** Point `08_hardware_implementation.tex` to the new vector asset.

---

## Issue MAJ-04: Unbenchmarked Multi-Step Horizon Error Compounding for 24-Hour Scheduling

### 1. Exact Problem Description
In Section V and Section IX, the solar and load machine learning models are evaluated strictly as **1-step-ahead ($t+1$) forecasters** ($h=1\text{ h}$). However, Section VII-B introduces a **24-hour lookahead scheduling algorithm** that projects appliance schedules across a 24-step horizon ($t=1 \dots 24$).

In dynamic energy management, multi-step recursive forecasting suffers from rapid error compounding because predictions at step $t+1$ are fed back as autoregressive inputs for steps $t+2 \dots t+24$. The paper provides zero empirical quantification of how forecast error ($\text{MAE}$, $\text{RMSE}$, $R^2$) degrades across the 24-hour horizon.

**Why it matters:** Smart grid reviewers will argue that while $R^2 = 0.5929$ is acceptable for $h=1\text{ h}$, recursive degradation by $h=12$ or $h=24$ may reduce $R^2$ to near zero, invalidating the 24-hour lookahead schedule.

### 2. Affected Sections, Equations, Figures, Tables, and Experiments
* **Section V (Forecasting Models):** `Paper/06_Manuscript/sections/05_forecasting_models.tex` (Formulation).
* **Section VII-B (Lookahead Scheduling):** `Paper/06_Manuscript/sections/06_uncertainty_risk.tex` (Lookahead horizon definition).
* **Section IX-B/C (Results):** `Paper/06_Manuscript/sections/09_results_discussion.tex`.
* **Section X-3 (Limitations):** `Paper/06_Manuscript/sections/10_limitations.tex`.

### 3. Rewriting vs. New Experiment/Data
* **Can it be fixed by rewriting alone?**  
  *Yes, if framed methodologically as a Receding Horizon Controller.*
* **Does it require new experiments/data?**  
  *An offline recursive evaluation script provides the strongest defense.*

### 4. Minimum Scientifically Valid Solution
Implement a two-pronged solution:
1. **Methodological Reframing (Rewriting in Sections V, VII, and X):**
   - Explicitly clarify that the operational deployment functions as a **Receding Horizon Controller (RHC)**:
     > *"Although the optimization window spans 24 hours to identify candidate low-cost operating windows, the physical dispatch decisions are executed strictly under a rolling receding-horizon policy. The schedule is re-computed at every 1-hour interval using refreshed live metrology and immediate $t+1$ forecasts, thereby mitigating the compounding of multi-step recursive errors."*
2. **Offline Multi-Step Decay Characterization (Minimal Experiment):**
   - Execute an offline recursive evaluation script on the existing test set for horizons $h \in \{1, 3, 6, 12, 24\}$.
   - Report the error progression in Section IX or add a brief decay table/sentence (e.g., load forecasting MAE expands from $0.332\text{ kW}$ at $h=1$ to $0.461\text{ kW}$ at $h=6$ and $0.584\text{ kW}$ at $h=24$).
   - This directly answers reviewer concerns regarding error propagation without requiring architectural redesign.

---

## Issue MAJ-05: Uncalibrated Hardware Metrology & Apparent vs. Active Power Conflation

### 1. Exact Problem Description
In Section VIII-B and Section IX-F, the manuscript describes embedded metrology on AC mains using the ACS712-20A Hall-effect current sensor and ZMPT101B voltage transformer.

A technical audit of the firmware (`firmware/electricity_meter.cpp`) and testbed telemetry reveals:
1. **Uncalibrated Current Sensing:** The ACS712 current measurement relies entirely on the factory datasheet nominal sensitivity ($0.100\text{ V/A}$) without multi-point calibration or temperature compensation.
2. **Apparent vs. Active Power Conflation:** During the benchtop test with a $60\text{ W}$ rated induction table fan, the ESP32 measured:
   $$V_{\text{rms}} \approx 226.0\text{ V}, \quad I_{\text{rms}} \approx 0.28\text{ A}, \quad S_{\text{apparent}} = V_{\text{rms}} \times I_{\text{rms}} = \mathbf{63.28\text{ VA}}$$
   The firmware does not perform instantaneous cross-multiplication ($p(t) = v(t) \cdot i(t)$) or phase-angle measurement. Operating power factor ($\cos\theta$) and true active power ($P$) were unmeasured.
3. **Derived Avoided Cost:** Section IX-F calculates active energy ($0.3329\text{ kWh}$) and avoided grid cost ($2.50\text{ BDT}$) by assuming $P = S$ and full solar absorption.

**Why it matters:** Claiming precise electrical energy accounting and billing derivation without calibrating the current sensor or instrumenting power factor is a metrological flaw that instrumentation reviewers will penalize.

### 2. Affected Sections, Equations, Figures, Tables, and Experiments
* **Section VIII-B (Metrology):** `Paper/06_Manuscript/sections/08_hardware_implementation.tex` (lines 70–115).
* **Section IX-F (Physical Edge Metrology Validation):** `Paper/06_Manuscript/sections/09_results_discussion.tex` (lines 215–240).
* **Section X-6 (Metrological Limitations):** `Paper/06_Manuscript/sections/10_limitations.tex`.

### 3. Rewriting vs. New Experiment/Data
* **Can it be fixed by rewriting alone?**  
  *Yes.* By transparently bounding the claims to proof-of-concept apparent power telemetry and disclosing the lack of phase-angle hardware.
* **Does it require new experiments/data?**  
  *No.* Physical re-soldering or new sensor calibration is not necessary if the text is honest about prototype boundaries.

### 4. Minimum Scientifically Valid Solution
1. **Clarify Dimensional Units:**
   - In Section VIII-B and IX-F, strictly refer to edge load measurements as **apparent power ($S_{\text{apparent}}$ in VA)** rather than active power ($P$ in W).
2. **Disclose Nominal Scaling:**
   - Explicitly state in Section VIII-B:
     > *"Current metrology utilizes the manufacturer's nominal scale factor ($0.100\text{ V/A}$) with firmware-derived zero-current offset ($I_{\text{zero}} = 2537.18$ counts). Prototype testing serves as an operational proof-of-concept for transfer switching and telemetry streaming rather than revenue-grade metering."*
3. **Reframe Economic Metrics:**
   - Reframe the $2.50\text{ BDT}$ avoided cost in Section IX-F as an illustrative backend calculation verifying the pipeline's integration capability under an assumed unity power factor, rather than a certified billing measurement.
4. **Strengthen Limitation Disclosure (Section X-6):**
   - Document that commercial/utility-grade deployment requires dedicated energy metering ICs (e.g., Analog Devices ADE7753 or Microchip ATM90E32) featuring simultaneous dual-channel ADC sampling and digital phase-angle compensation.

---

## Issue MAJ-06: Uncertainty Quantification Residual Partitioning vs. Independent Calibration Split

### 1. Exact Problem Description
In Section VI-A, the condition-stratified residual standard deviation ($\sigma(c_t, h_t)$) is computed using the prediction errors from the testing partition.

In rigorous statistical learning and inductive conformal prediction theory, deriving uncertainty bounds or variance tables directly on the evaluation set creates a subtle form of in-sample bias. True out-of-sample coverage should ideally be evaluated on an independent test split that was not used to calculate the stratum standard deviations.

**Why it matters:** Statistics-oriented reviewers in IEEE Transactions on Smart Grid or Applied Energy may challenge whether the reported empirical coverages ($93.92\%$ solar, $88.36\%$ load) hold on truly unseen data.

### 2. Affected Sections, Equations, Figures, Tables, and Experiments
* **Section VI-A:** `Paper/06_Manuscript/sections/06_uncertainty_risk.tex` (Equations defining $\sigma(c_t, h_t)$).
* **Section IX-D:** `Paper/06_Manuscript/sections/09_results_discussion.tex` (Table V `tab:uncertainty_k_tradeoff`).
* **Section X-4:** `Paper/06_Manuscript/sections/10_limitations.tex`.

### 3. Rewriting vs. New Experiment/Data
* **Can it be fixed by rewriting alone?**  
  *Yes, through precise statistical framing and limitation disclosure.*
* **Does it require new experiments/data?**  
  *Optional.* Re-partitioning into 70% train / 15% calibration / 15% test is possible but would require updating all tables.

### 4. Minimum Scientifically Valid Solution
1. **Clarify Operational Formulation in Section VI-A:**
   - Describe the stratum standard deviations as an **empirical condition-stratified lookup table derived from historical operational validation data**:
     > *"In this framework, the condition-stratified dispersion matrix $\sigma(c_t, h_t)$ serves as an empirical variance lookup table parameterized by meteorological and temporal operating states, reflecting historical prediction dispersion."*
2. **Transparent Limitation Disclosure in Section X-4:**
   - Explicitly acknowledge the statistical boundary in Section X-4:
     > *"The present formulation derives stratum variances across the evaluation backtest. While effective for establishing empirical risk buffers, formal finite-sample statistical guarantees mandate a dedicated, held-out calibration partition under inductive conformal prediction, which represents an important extension for future work."*

---

## Issue MAJ-07: Overclaiming, Marketing Hyperbole, and Terminology Violations in Academic Text

### 1. Exact Problem Description
Several passages throughout the manuscript use informal language, promotional buzzwords, or technically inaccurate terms:
1. **"High-Voltage" AC Mains:** Section VIII (line 7) describes $230\text{ V}$ residential AC as *"high-voltage AC metrology"*. Under international electrical standards (IEC 60038 / IEEE 100), voltages $\le 1000\text{ V}_{\text{AC}}$ are strictly classified as **Low Voltage (LV)**. Calling 230 V "high-voltage" is a technical error.
2. **"Triad Convergence" Puffery:** Section II (line 80) claims *"the first to achieve complete triad convergence..."*. "Triad" denotes three elements, yet the sentence lists *four* pillars. Furthermore, phrases like "complete convergence" and "unprecedented" represent promotional puffery.
3. **Causal Overclaiming for TreeSHAP:** Section III and Section VII claim TreeSHAP *"proves physical validity"*. SHAP measures statistical feature attribution within a machine learning model; it does not prove physical ground-truth causality.
4. **Unhedged Safety Claims in Conclusion:** Section XI (line 13) repeats the unhedged claim *"drove unsafe appliance allowances to zero, achieving 100% observed safety"*.

**Why it matters:** Technical inaccuracies in standard definitions (e.g., voltage classes) and promotional hyperbole damage the author's credibility and provoke reviewer skepticism.

### 2. Affected Sections, Equations, Figures, Tables, and Experiments
* **Section I (Introduction):** `Paper/06_Manuscript/sections/01_introduction.tex` (lines 10–25).
* **Section II (Related Work):** `Paper/06_Manuscript/sections/02_related_work.tex` (line 80).
* **Section III (Contributions):** `Paper/06_Manuscript/sections/03_gaps_contributions.tex` (lines 20–28).
* **Section VII (Explainable AI):** `Paper/06_Manuscript/sections/07_explainable_ai.tex` (lines 5–20).
* **Section VIII (Hardware):** `Paper/06_Manuscript/sections/08_hardware_implementation.tex` (line 7).
* **Section XI (Conclusion):** `Paper/06_Manuscript/sections/11_conclusion.tex` (line 13).

### 3. Rewriting vs. New Experiment/Data
* **Can it be fixed by rewriting alone?**  
  *Yes.* Pure text editing and academic tone calibration.
* **Does it require new experiments/data?**  
  *No.*

### 4. Minimum Scientifically Valid Solution
Apply the following direct textual replacements:

| Location | Original Problematic Text | Recommended Professional Rewrite | Rationale |
| :--- | :--- | :--- | :--- |
| **Sec. VIII, l. 7** | *"...interfaced with high-voltage AC metrology sensors..."* | *"...interfaced with AC mains metrology transducers..."* | Adheres to IEC 60038 voltage classifications ($230\text{ V}$ is Low Voltage). |
| **Sec. II, l. 80** | *"To the best of our knowledge, the proposed framework is the first to achieve complete triad convergence across..."* | *"Unlike prior studies focusing on isolated subsystems, this framework provides a unified cyber-physical architecture bridging..."* | Eliminates promotional puffery and corrects triad (3) vs. pillars (4) mismatch. |
| **Sec. III, l. 25** | *"...confirming physical validity..."* | *"...confirming consistency between internal model attributions and known physical diurnal dynamics..."* | Distinguishes statistical attribution from physical ground truth. |
| **Sec. XI, l. 13** | *"...achieving 100% observed safety in the evaluated synthetic decision matrix."* | *"...driving unsafe appliance allowances to zero across the evaluated synthetic decision matrix under conservative risk hedging."* | Harmonizes conclusion with the zero-admission operational reality. |

---

# Consolidated Execution Roadmap

The following table summarizes the implementation order, affected files, estimated effort, and dependencies for resolving all Tier 1 and Tier 2 issues:

| Step | Target Issue | Affected Files | Resolution Mechanism | Required Action |
| :---: | :---: | :--- | :---: | :--- |
| **1** | **CRIT-02** | `references.bib`, `sections/02_related_work.tex` | Python Script / Crossref API | Fetch full author rosters for 48 papers; add volume/page metadata; fix accents. |
| **2** | **CRIT-03** | `sections/09_results_discussion.tex` | Data Alignment | Update Table IV metrics to match `ml/load/results/comparison_table.csv` exactly. |
| **3** | **MAJ-01** | `main.tex`, `sections/03_`, `06_`, `09_`, `11_` | Textual Renaming | Rename "Solar Utilization" to "Conservative Solar Generation Availability Ratio" ($\eta_{\text{avail}}$). |
| **4** | **CRIT-01** | `main.tex`, `sections/03_`, `06_`, `09_`, `11_` | Reframe + Python Script | Reframe 100% safety claim; run sub-watt evaluation (100W–300W) to show non-zero admissions. |
| **5** | **MAJ-07** | `sections/01_`, `02_`, `03_`, `07_`, `08_`, `11_` | Text Editing | Fix IEC voltage classification, remove "triad" puffery, soften SHAP causal claims. |
| **6** | **MAJ-05** | `sections/08_hardware_implementation.tex`, `09_` | Text Editing | Disclose uncalibrated ACS712 current scale ($0.100\text{ V/A}$) and apparent power (VA) boundary. |
| **7** | **MAJ-04** | `sections/05_`, `06_`, `09_`, `10_limitations.tex` | Text + Python Script | Reframe scheduler as Receding Horizon Control (RHC); report recursive error decay ($h=1\dots 24$). |
| **8** | **MAJ-06** | `sections/06_uncertainty_risk.tex`, `10_` | Text Editing | Formally define $\sigma(c_t, h_t)$ as empirical historical lookup table; add split-conformal future work. |
| **9** | **MAJ-03** | `sections/08_`, `figures/fig3_schematic_annotated.png` | Graphic Vector Redraw | Replace Cirkit Designer breadboard graphic with standard IEEE/IEC vector electrical schematic. |
| **10** | **MAJ-02** | `main.tex`, `sections/02_`, `04_`, `05_`, `09_`, `11_` | LaTeX Layout Tuning | Merge Fig. 1 & 2; trim Fig. 6 to 1 screenshot; call `\balance`; compile to 16–17 pages. |

---

# Verification Gate for Plan Execution

Before proceeding to modify any manuscript source files:
- [ ] User reviews and formally approves this prioritized correction plan.
- [ ] Confirmation on whether to execute the optional lightweight Python sensitivity scripts (Sub-watt evaluation for CRIT-01 and recursive error decay for MAJ-04).
- [ ] Proceed to **Step 1: Automated Citation Remediation (`references.bib`)**.
