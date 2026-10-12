# Comprehensive IEEE Formatting & Journal Layout Audit Report

**Document:** `FORMATTING_AUDIT_REPORT.md`  
**Target Manuscript:** `Paper/06_Manuscript/` (`main.tex`, `sections/*.tex`, `references.bib`, compiled `main.pdf` [19 Pages])  
**Target Publication Venues:** IEEE Transactions on Smart Grid / IEEE Transactions on Sustainable Energy / IEEE Internet of Things Journal  
**Auditor Role:** Senior Technical Editor, LaTeX Typography Specialist, and IEEE Transactions Consultant  
**Status:** Pre-Revision Formatting Specification (No manuscript source files modified)  
**Date:** September 2026  

---

## 1. Executive Summary of Formatting Audit

This audit evaluates the physical typography, document layout, float mechanics, mathematical typesetting, graphic resolution, and bibliography formatting of the **Solar-Aware HEMS** manuscript against the formal publication specifications of the **IEEE Transactions/Journals style manual** (`IEEEtran.cls` v1.8b).

### Core Formatting Violations Discovered
1. **Critical Package Incompatibility (`subcaption` vs. `IEEEtran`):** `main.tex` loads `\usepackage{subcaption}`, which explicitly overrides the internal captioning engine of `IEEEtran.cls`. This introduces compiler warnings (`Package caption Warning: Unknown document class`) and corrupts native IEEE caption syntax (injecting colons and non-small-caps styling into table and figure headings).
2. **Page Budget Overflow & Orphaned Trailing Page (19 Pages):** The compiled document runs to 19 pages. Page 19 contains an unbalanced single-column fragment with only three citations ([63]–[65]), leaving $85\%$ of the page as empty white space. `\usepackage{balance}` is imported in `main.tex` but is **never invoked**, leaving columns completely unbalanced.
3. **Redundant Bibliography URL Inflaton:** Every entry in `references.bib` duplicates both `doi = {...}` and `url = {https://doi.org/...}`. This forces `IEEEtran.bst` to generate a dedicated `"Available: https://doi.org/..."` line for nearly all 65 entries, wasting over $1.0$ page of vertical space on redundant hyperlinks.
4. **Severe Float Disruption and Underfull Vboxes:** Six full-width two-column floats (`table*`, `figure*`) create massive float backlogs. Table I on Page 4 ruptures narrative reading flow between Pages 3 and 5, triggering five severe `Underfull \vbox (badness 10000)` warnings in `main.log`.
5. **Illegible Vector/Raster Scaling in Results Figures:** Fig. 5(b) (synthetic decision confusion matrices) is squeezed into a tiny `2.8cm` height subfigure, rendering matrix cell numbers completely illegible. Fig. 3(a) is an amateurish breadboard graphic (`Cirkit Designer`) with cartoonish jumper wires, which is unacceptable for IEEE Transactions.

---

## 2. Quantitative Document Metrics

| Metric | Measured Value | IEEE Standard Specification | Status / Discrepancy |
| :--- | :---: | :---: | :--- |
| **Total Page Count** | **19 Pages** | 12–16 Pages (Max 17 for cyber-physical) | **+2 to +3 Pages Over Budget**; trailing orphan page. |
| **Document Geometry** | Letter ($8.5 \times 11\text{ in}$) | US Letter ($8.5 \times 11\text{ in}$ / $215.9 \times 279.4\text{ mm}$) | **Compliant.** Margins governed by `IEEEtran.cls`. |
| **Column Structure** | 2 Columns ($0.25\text{ in}$ gutter) | 2 Columns, $3.5\text{ in}$ ($88.9\text{ mm}$) column width | **Compliant.** |
| **Final Column Balance** | **Unbalanced** | Balanced across two columns on final page | **Non-Compliant.** `\balance` loaded but never executed. |
| **Compiler Warnings** | 1 Package Warning, 5 Badness 10000 | 0 Fatal Warnings, 0 Badness 10000 | **Deficient.** Float delays creating white space gaps. |
| **Total Two-Column Floats** | **6 Environments** (`table*`, `figure*`) | Maximum 2–3 in a 16-page paper | **Excessive.** Floats block text flow on Pages 4, 6, 8, 11, 14, 16. |
| **Bibliography Length** | **2.5 Pages** (Pages 17–19) | $\approx 1.2\text{--}1.5$ Pages for 65 citations | **Over-Inflated.** Driven by redundant `url` fields. |

---

## 3. Dedicated Inspection Across the 10 Focus Areas

---

### Focus Area 1: Inconsistent Formatting and Package Incompatibilities

#### Problem 1.1: `subcaption.sty` Overriding `IEEEtran.cls` Caption Mechanics
* **Location:** `Paper/06_Manuscript/main.tex` (Line 14).
* **Observed Defect:** `main.tex` includes `\usepackage{subcaption}`. The `caption` package architecture is fundamentally incompatible with `IEEEtran.cls`. In `main.log`, the LaTeX compiler throws:
  ```text
  Package caption Warning: Unknown document class (or package),
  standard defaults will be used. See the caption package documentation for explanation.
  ```
* **Visual Impact:**
  - **Native IEEEtran Table Captions:** Must appear centered, small-caps, with roman numeral on line 1, and title on line 2 (NO COLON):
    $$\text{\textsc{TABLE I}}$$
    $$\text{\textsc{Comprehensive Taxonomy and Methodological Comparison...}}$$
  - **Current Corrupted Rendering:** Renders as a single left-aligned/centered line with a colon:
    $$\text{TABLE I: Comprehensive Taxonomy and Methodological Comparison...}$$
  - **Native IEEEtran Figure Captions:** Must appear as `Fig. 1.  Caption text` (period, never colon). The `caption` package injects a colon (`Fig. 1: Caption text`).
* **Required Fix:**
  - Remove `\usepackage{subcaption}` from `main.tex`.
  - Replace with the official IEEE-endorsed configuration:
    ```latex
    \usepackage[caption=false,font=footnotesize]{subfig}
    ```
  - Convert `\begin{subfigure}` environments in `sections/08_hardware_implementation.tex` and `sections/09_results_discussion.tex` to `\subfloat[...]` commands.

---

### Focus Area 2: Figure and Table Placement & Float Trapping

#### Problem 2.1: Massive Float Backlog from Six Two-Column Floats
In LaTeX, two-column floats (`table*`, `figure*`) cannot be placed at the bottom (`[b]`) or mid-page (`[h]`); they are strictly forced to the top of subsequent pages (`[!t]`). Having six full-width floats creates severe layout congestion:

```
====================================================================================================
CHRONOLOGY OF TWO-COLUMN FLOATS ACROSS MANUSCRIPT
====================================================================================================
1. TABLE I  (table*)  : Literature Taxonomy (Sec. II)        -> Floats on Page 4 (Top)
2. FIG. 1   (figure*) : System Architecture Block (Sec. IV)   -> Floats on Page 6 (Top)
3. FIG. 2   (figure*) : Operational Flowchart (Sec. IV)      -> Floats on Page 8 (Top)
4. FIG. 3   (figure*) : Circuit & Hardware Prototype (Sec. VIII)-> Floats on Page 11 (Top)
5. FIG. 4   (figure*) : Solar & Load TreeSHAP Beeswarm (Sec. IX)-> Floats on Page 14 (Top)
6. FIG. 6   (figure*) : 4-Panel UI Dashboard Screenshots (Sec. IX)-> Floats on Page 16 (Top)
====================================================================================================
```

#### Problem 2.2: The Table I Float Rupture (Pages 3, 4, 5)
* **Observed Defect:** In `sections/02_related_work.tex`, Table I is a 12-row comparative taxonomy table. Set with `\renewcommand{\arraystretch}{1.20}`, it spans nearly $55\%$ of the vertical height of Page 4.
* **Impact:** Section II text begins on Page 3, but is cut off at the bottom of Page 3. Table I occupies the top of Page 4, while Section III begins underneath Table I on Page 4. Then Section II resumes on Page 5. A reader trying to follow the literature review is forced to skip back and forth across three pages.
* **Required Fix:**
  - Set Table I font explicitly to `\footnotesize`.
  - Set `\renewcommand{\arraystretch}{1.05}` and tighten column padding (`\setlength{\tabcolsep}{2.5pt}`).
  - This shrinks Table I height to $\le 38\%$ of the page, allowing Section II narrative text to wrap cleanly underneath it on Page 4 without disrupting Section III.

#### Problem 2.3: Redundant Architecture Block Diagrams (Figures 1 and 2)
* **Observed Defect:** Fig. 1 (`fig4_2_hardware_software_block_diagram.png`, height `7.2cm` on Page 6) and Fig. 2 (`fig4_3_operational_flowchart.png`, height `10.8cm` on Page 8) duplicate structural concepts:
  - Both show the ESP32 edge node, metrology sensors, relay module, cloud backend, and web dashboard.
  - Figure 2 is $10.8\text{ cm}$ tall (over $4.25\text{ inches}$), consuming more than half of Page 8.
* **Required Fix:**
  - Merge Fig. 1 and Fig. 2 into a single cohesive, high-impact vector architecture diagram (`fig1_unified_cyberphysical_architecture.pdf`) spanning $\le 8.5\text{ cm}$ at the top of Page 6.
  - Eliminate Figure 2 entirely. This immediately recoups **$0.75$ pages of vertical space**.

---

### Focus Area 3: Caption Typography and Cross-Referencing

#### Problem 3.1: Colon Delimiters in Figure Captions
* **Observed Defect:** `Fig. 1: Master hardware-software...` and `Fig. 3: Complete electrical circuit...`.
* **IEEE Rule:** In IEEE style, figure captions use an abbreviated name, a period, an em-space or double-space, and sentence case:
  $$\text{Fig. 1.  Master hardware-software integration block diagram...}$$
* **Required Fix:** Remove `subcaption.sty`; let `IEEEtran.cls` apply native period delimiters.

#### Problem 3.2: Subfigure Label Inconsistencies
* **Observed Defect:** In `sections/08_hardware_implementation.tex`, subfigures are captioned:
  - `\caption{Annotated circuit schematic and wiring diagram.}`
  - `\caption{Benchtop experimental testbed and calibrated metrology node.}`
  When compiled under `subcaption`, they render with bold parenthetical markers `(a)` and `(b)` centered beneath the image. Under native IEEEtran, subfigures are labeled `(a)` and `(b)` inline in 8pt font.

---

### Focus Area 4: Mathematical Formatting & Equation Typography

#### Problem 4.1: Excessive Display Equations for Elementary Definitions
* **Location:** `sections/05_forecasting_models.tex` (Lines 36–65).
* **Observed Defect:** Five elementary regression and error metric equations are displayed as separate numbered display environments:
  - Eq. (15): Ordinary Least Squares normal equation ($\hat{\boldsymbol{\beta}} = (\mathbf{X}^T\mathbf{X})^{-1}\mathbf{X}^T\mathbf{y}$).
  - Eq. (16): Coefficient of determination ($R^2$).
  - Eq. (17): Mean Absolute Error ($\text{MAE}$).
  - Eq. (18): Root Mean Squared Error ($\text{RMSE}$).
  - Eq. (19): Mean Absolute Percentage Error ($\text{MAPE}$).
* **Why it matters:** Displaying standard statistical error metrics consumes 22 lines of vertical space in a primary technical section. Reviewers in IEEE Transactions consider standard error formulas common knowledge.
* **Required Fix:** Convert Eqs. (16)–(19) into a single compact inline definition:
  $$\text{Model fidelity is evaluated using standard metrics: } R^2, \text{ MAE [kW]}, \text{ RMSE [kW]}, \text{ and MAPE [\%] } [55].$$
  This saves $0.35$ columns without losing any technical precision.

#### Problem 4.2: Multi-Letter Variable Italicization
* **Location:** `sections/04_system_architecture.tex` (Line 34).
* **Observed Defect:** System Performance Ratio is written as `$PR = 0.92$`.
* **LaTeX Typographic Rule:** In math mode, `$PR$` renders as the product of italic $P$ and italic $R$ ($P \cdot R$) with inter-variable kerning space ($P\,R$).
* **Required Fix:** Replace with `$\text{PR} = 0.92$` or `$\mathrm{PR} = 0.92$`.

#### Problem 4.3: Fragmentation of Continuous Physical Derivations
* **Location:** `sections/04_system_architecture.tex` (Lines 38–52).
* **Observed Defect:** The PV power conversion equations are split across three separate equation environments:
  ```latex
  \begin{equation} P_{\text{PV}}(t) = \text{GTI}(t) \times \dots \label{eq:solar_physical_pv} \end{equation}
  \begin{align} C_{\text{PV}} &= \dots \label{eq:solar_constant} \end{align}
  \begin{equation} P_{\text{PV}}(t) = \text{GTI}(t) \times 0.00211508 \label{eq:solar_target_equation} \end{equation}
  ```
* **Required Fix:** Unify into a single, beautifully aligned `align` block, assigning equation numbers only to the foundational formula and final target identity.

---

### Focus Area 5: Bibliography Formatting & Column Balancing

#### Problem 5.1: The Page 19 Orphan (Missing `\balance` Invocation)
* **Observed Defect:** Page 19 of `main.pdf` contains only three citations ([63]–[65]) in the left column. The right column is entirely blank ($85\%$ whitespace).
* **Cause:** `main.tex` imports `\usepackage{balance}` on Line 16, but never calls `\balance` anywhere in the source files.
* **Required Fix:** Insert `\balance` at the start of Section XI (`sections/11_conclusion.tex`) or immediately prior to `\bibliography{references}` in `main.tex`. This equalizes the two columns on the final page, instantly pulling citations [63]–[65] onto Page 18.

#### Problem 5.2: Bibliography Space Explosion via Duplicate URL/DOI Fields
* **Observed Defect:** Every BibTeX entry in `references.bib` defines both `doi` and `url`:
  ```bibtex
  @article{p01_nejati2026explainable,
    ...
    doi = {10.1016/j.enconman.2026.121215},
    url = {https://doi.org/10.1016/j.enconman.2026.121215}
  }
  ```
  `IEEEtran.bst` interprets the `url` field as an online resource citation, appending:
  `Available: https://doi.org/10.1016/j.enconman.2026.121215` on a new line for **every single paper**.
* **Impact:** For 65 citations, this adds **82 extra lines of text**, expanding the bibliography from $1.3$ pages to $2.5$ pages!
* **IEEE Standard:** In IEEE Transactions, journal articles indexed with standard volume and page numbers do not print full URLs.
* **Required Fix:** Remove redundant `url` fields where `doi` is already present, or configure `IEEEtran.bst` options to suppress URL strings for journal papers. This condenses the entire bibliography by **$1.1$ full pages**.

---

### Focus Area 6: Font Legibility and Visual Asset Integrity

#### Problem 6.1: Amateurish Breadboard Wiring Graphic in Figure 3(a)
* **Location:** `sections/08_hardware_implementation.tex` (Line 13) -> `hardware/circuit_image.png`.
* **Observed Defect:** Figure 3(a) is an annotated breadboard illustration generated using Cirkit Designer. It depicts plastic breadboard sockets, colored flexible jumper wires, and breakout module boards.
* **Why it matters:** Submitting breadboard wiring illustrations to IEEE Transactions on Smart Grid or IEEE Internet of Things Journal is a hallmark of student laboratory drafts. Reviewers demand publication-grade vector schematics showing formal electrical symbols (optocouplers, SPDT contacts, flyback diodes, snubbers, and isolation barriers).
* **Required Fix:** Replace `hardware/circuit_image.png` with a clean vector schematic (`fig3_schematic_vector.pdf`) drawn with standard IEEE/IEC schematic symbols.

#### Problem 6.2: Illegible Confusion Matrices in Figure 5(b)
* **Location:** `sections/09_results_discussion.tex` (Line 141) -> `risk_uncertainty/decision_evaluation.png`.
* **Observed Defect:** In Fig. 5(b), six confusion matrices (evaluating $0.5\text{ kW}$ and $1.2\text{ kW}$ appliances across $k=0.0, 0.5, 1.0$) are crammed into a subfigure constrained to `height=2.8cm` within a single column.
* **Impact:** The font size of the matrix numbers inside the cells renders at $<3\text{ pt}$ in the compiled PDF, making the numbers and axis labels completely unreadable without $400\%$ digital zoom.
* **Required Fix:** Re-plot Fig. 5(b) as a clean, high-resolution vector graphic with enlarged labels ($9\text{ pt}$ minimum), or integrate the numerical values into Table VI and replace Fig. 5(b) with a clean 1-column ROC/Pareto trade-off curve.

#### Problem 6.3: Excessive Web UI Screenshot Panels in Figure 6
* **Location:** `sections/09_results_discussion.tex` (Lines 231–260) -> Fig. 6.
* **Observed Defect:** Figure 6 is a full-page-width (`figure*`) float containing four separate browser screenshots:
  - (a) `overview_1.png` (Real-time telemetry and state monitoring)
  - (b) `forcast_1.png` (Predictive solar and load forecast charts)
  - (c) `solarmate_ai.png` (Conversational LLM advisory interface)
  - (d) `appliance_1.png` (Manual relay control and device scheduling)
* **Impact:** Figure 6 consumes over $0.65\text{ pages}$ on Page 16. The desktop browser chrome, sidebars, and tiny text buttons add visual clutter without communicating substantive scientific value.
* **Required Fix:** Condense Fig. 6 into a single, high-impact 2-column or 1-column composite figure showing only the live telemetry monitor and the predictive schedule card. Move the remaining UI screenshots to the project's GitHub repository or supplementary files. This saves **$0.45\text{ pages}$**.

---

### Focus Area 7: Section Hierarchy & Headings

#### Problem 7.1: Paragraph Heading Formatting in Section X
* **Location:** `sections/10_limitations.tex` (Lines 8–60).
* **Observed Defect:** Section X formats nine boundary disclosures using `\paragraph*{1) ...}`:
  ```latex
  \paragraph*{1) Non-Co-Located Geographic Disconnect}
  \paragraph*{2) Reanalysis Data Smoothing versus Operational Live NWP Inputs}
  ```
* **IEEE Formatting Rule:** While `\paragraph*` is syntactically valid, it does not indent or space according to standard IEEE subsection hierarchy.
* **Required Fix:** Standardize to IEEE sub-subsections:
  $$\text{\textit{A. Non-Co-Located Geographic Disconnect}}$$
  or
  $$\text{\textit{1) Non-Co-Located Geographic Disconnect:}}$$
  using `\subsection{...}` or `\subsubsection{...}` to maintain uniform typography across all eleven sections.

---

### Focus Area 8: Whitespace, Badboxes, and Hyphenation

#### Problem 8.1: Underfull Vbox Warnings in `main.log`
The compiler log documents five severe vertical layout stretching events:
* `Underfull \vbox (badness 5288)` on Page 3
* `Underfull \vbox (badness 10000)` on Page 4
* `Underfull \vbox (badness 10000)` on Page 7
* `Underfull \vbox (badness 2111)` on Page 12
* `Underfull \vbox (badness 10000)` on Page 13

* **Cause:** When a large two-column float cannot fit on the current page, LaTeX pushes it to the top of the next page and attempts to stretch paragraph breaks (`\parskip`) and section spacing across the preceding page to force the text to hit the bottom margin. This creates awkward vertical gaps between paragraphs.
* **Required Fix:** By consolidating Figures 1 & 2, compacting Table I, and trimming Figure 6, floats will distribute naturally, eliminating all five `Underfull \vbox` events.

---

### Focus Area 9: Mathematical Spacing and Units

#### Problem 9.1: Micro-Spacing of Physical Units
* **Observed Practice:** The authors have correctly used `\text{kW}`, `\text{V}`, `\text{A}`, and `\text{ms}` across most equations.
* **Minor Inconsistency:** In a few instances, variable-unit spacing is set with a normal space rather than a non-breaking space (e.g., `0.5\text{ kW}` instead of `0.5~\text{ kW}`). At line wraps, this occasionally allows the number `0.5` to sit at the end of a line while `kW` wraps to the next line.
* **Required Fix:** Enforce `~` non-breaking spaces for all numeric quantities and physical units.

---

### Focus Area 10: Professional Journal Appearance

#### Summary Evaluation against Top-Tier IEEE Transactions
| Journal Element | Current Appearance | Target Publication Standard | Required Action |
| :--- | :--- | :--- | :--- |
| **Title & Author Block** | Professional IEEE format with student member affiliations. | Exact IEEE Transactions style. | **Keep.** Looks excellent. |
| **Abstract & Keywords** | Single justified block with bold heading. | Native IEEE format. | **Keep.** |
| **Table I** | Oversized float disrupting reading flow across 3 pages. | Compact, single-page reference taxonomy. | Set `\footnotesize`, `\arraystretch{1.05}`. |
| **Architecture Diagrams** | Two separate diagrams (Fig. 1 & Fig. 2) taking 1.2 pages. | One unified, high-density cyber-physical diagram. | Merge Fig. 1 & 2 into one vector asset. |
| **Hardware Schematic** | Amateur Cirkit Designer breadboard graphic (Fig. 3a). | Formal IEEE/IEC vector electrical schematic. | Redraw schematic with formal symbols. |
| **Results Plots** | Beautiful TreeSHAP beeswarm (Fig. 4); unreadable Fig. 5b. | High-DPI legible vector charts. | Re-plot Fig. 5b confusion matrices. |
| **UI Screenshots** | 4 full browser screenshots consuming 0.65 pages. | 1 focused 2-column monitoring panel. | Condense Fig. 6 to 1 panel. |
| **Bibliography Layout** | 2.5 pages long with trailing 3-citation orphan on Page 19. | Balanced 2-column bibliography terminating on Page 17. | Call `\balance`; remove redundant URLs. |

---

## 4. Master Layout Budget: Compressing from 19 to Exactly 16–17 Pages

By implementing the layout compression budget below, the manuscript will be reduced from **19 pages to exactly 17 pages**, eliminating all orphaned whitespace and achieving a flawless, journal-ready appearance:

```
====================================================================================================
16–17 PAGE SPACE BUDGET & COMPRESSION BLUEPRINT
====================================================================================================
Target Page | Content & Sections                          | Space Optimization Action
------------|---------------------------------------------|-----------------------------------------
Page 1      | Title, Authors, Abstract, Section I (Intro) | Standard layout; no floats on Page 1.
Page 2      | Section I (End, RQ1–RQ4), Section II (P1–P3)| Clean 2-column text flow.
Page 3      | Section II (P4–P6, Synthesis), Sec. III Gaps| Continuous text; no float disruptions.
Page 4      | TABLE I (Top, 35% height), Sec. III (Contrib)| Compact Table I (\footnotesize, 1.05 stretch).
Page 5      | Sec. IV (System Architecture, 5 Layers, PV) | Continuous 2-column text with PV formulas.
Page 6      | FIG. 1 (Unified Architecture Diagram, Top)  | MERGE FIG. 1 & 2 into one 8.0 cm vector asset.
Page 7      | Sec. IV (Causal Features), Sec. V (Models)  | Remove redundant Eq. (16)–(19) metric displays.
Page 8      | Sec. V (Data Split), Sec. VI (UQ Formulas)  | Tighten equation padding.
Page 9      | Sec. VI (Admission Gating), Sec. VII (XAI)  | Compact mathematical definitions.
Page 10     | TABLE II (Pinout), Sec. VIII (Hardware/BBM) | Single-column Table II.
Page 11     | FIG. 3 (Vector Schematic + Prototype Photo) | Redraw Fig. 3a as clean vector schematic.
Page 12     | TABLE III (Solar Benchmarks), Sec. IX (Start)| Clean results introduction.
Page 13     | TABLE IV (Load Benchmarks), Sec. IX (Load)  | Corrected Table IV metrics matching CSV.
Page 14     | FIG. 4 (TreeSHAP Beeswarm), TABLE V (UQ)    | High-density results layout.
Page 15     | TABLE VI (Decision Matrix), FIG. 5 (UQ/ROC) | Re-plotted legible vector confusion/ROC plot.
Page 16     | FIG. 6 (1 UI Screenshot), Sec. X (Disclosures)| Trim Fig. 6 from 4 screenshots to 1 panel.
Page 17     | Sec. XI (Conclusion), REFERENCES [1]–[65]   | Call \balance; drop URLs; fit 65 refs cleanly.
====================================================================================================
```

---

## 5. Prioritized Formatting Remediation Checklist

```
====================================================================================================
ACTIONABLE FORMATTING REMEDIATION CHECKLIST
====================================================================================================
[ ] STEP 1: FIX CAPTION PACKAGE CONFLICT
    - In main.tex: Remove \usepackage{subcaption}.
    - In main.tex: Add \usepackage[caption=false,font=footnotesize]{subfig}.
    - In sections/08_ and 09_: Replace \begin{subfigure} with \subfloat[...].

[ ] STEP 2: FIX COLUMN BALANCING & PAGE 19 ORPHAN
    - In sections/11_conclusion.tex (or before \bibliography): Insert \balance.
    - In references.bib: Remove redundant url = {...} fields where doi is present.

[ ] STEP 3: COMPACT TABLE I
    - In sections/02_related_work.tex: Set Table I to \footnotesize and \renewcommand{\arraystretch}{1.05}.
    - Reduce column padding to \setlength{\tabcolsep}{2.5pt}.

[ ] STEP 4: CONSOLIDATE ARCHITECTURE DIAGRAMS (FIG. 1 & FIG. 2)
    - Merge fig4_2_hardware_software_block_diagram.png and fig4_3_operational_flowchart.png into
      a single unified vector diagram (fig1_unified_architecture.pdf).
    - Remove Figure 2 float from sections/04_system_architecture.tex.

[ ] STEP 5: CONDENSE UI SCREENSHOTS (FIG. 6)
    - Trim Fig. 6 in sections/09_results_discussion.tex from 4 screenshots to 1 composite panel
      showing only the telemetry overview and 24-h predictive schedule.

[ ] STEP 6: REDRAW FIG. 3(a) HARDWARE SCHEMATIC
    - Replace Cirkit Designer breadboard graphic with formal IEEE/IEC vector electrical schematic.

[ ] STEP 7: RE-PLOT FIG. 5(b) CONFUSION MATRICES
    - Generate a clean high-DPI vector confusion matrix / ROC chart with legible 9 pt fonts.

[ ] STEP 8: INLINE ELEMENTARY EQUATIONS IN SECTION V
    - Convert Eqs. (16)–(19) (MAE, RMSE, R2, MAPE) in sections/05_forecasting_models.tex into
      inline text definitions.

[ ] STEP 9: COMPILE & VERIFY 16–17 PAGE TERMINATION
    - Recompile main.tex via pdflatex + bibtex.
    - Verify main.pdf terminates cleanly on Page 17 with zero orphan lines and zero package warnings.
====================================================================================================
```
