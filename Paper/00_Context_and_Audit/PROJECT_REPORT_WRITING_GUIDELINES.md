# Project Report Writing Guidelines Archive

**Target Document:** `Paper/00_Context_and_Audit/PROJECT_REPORT_WRITING_GUIDELINES.md`  
**Purpose:** Faithful archival and consolidation of all authentic writing rules, academic guidelines, claim constraints, and citation standards extracted directly from the existing Solar-Aware HEMS capstone repository.  
**Provenance Status:** 100% extracted from source files in `Project_Report/writing_guidelines/`. No rules have been simplified, diluted, or replaced with generic advice.

---

## Table of Source Documents

| Section | Source File Path | Core Scope |
| :--- | :--- | :--- |
| **Section 1** | [`Project_Report/writing_guidelines/SOLAR_HEMS_ACADEMIC_WRITING_MASTER.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/writing_guidelines/SOLAR_HEMS_ACADEMIC_WRITING_MASTER.md) | Supreme writing authority, core pipeline, math foundations, dual XAI boundary, style dynamics, and dataset guardrails. |
| **Section 2** | [`Project_Report/writing_guidelines/ACADEMIC_CLAIM_RULES.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/writing_guidelines/ACADEMIC_CLAIM_RULES.md) | Hierarchy of claims, epistemic discipline, prohibited claim patterns, and corpus-bounded literature qualifiers. |
| **Section 3** | [`Project_Report/writing_guidelines/ANTI_HALLUCINATION_RULES.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/writing_guidelines/ANTI_HALLUCINATION_RULES.md) | Zero-tolerance guardrails against phantom metrics, reverse architecture leaks, and 4-point literature verification checklist. |
| **Section 4** | [`Project_Report/writing_guidelines/IEEE_CITATION_RULES.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/writing_guidelines/IEEE_CITATION_RULES.md) | Numeric bracketed citation syntax, grammatical integration, multi-author rules, and BibTeX schema requirements. |
| **Section 5** | [`Project_Report/writing_guidelines/LATEX_RULES.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/writing_guidelines/LATEX_RULES.md) | Typesetting standards, `booktabs` table design, mathematical notation formatting, and figure resolution rules. |
| **Section 6** | [`Project_Report/writing_guidelines/LITERATURE_REVIEW_RULES.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/writing_guidelines/LITERATURE_REVIEW_RULES.md) | Thematic synthesis principles, tripartite claim separation, dataset provenance, and corpus-bounded qualifiers. |
| **Section 7** | [`Project_Report/writing_guidelines/WRITING_STYLE_GUIDE.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/writing_guidelines/WRITING_STYLE_GUIDE.md) | Academic tone, forbidden buzzwords, anti-AI mechanical template rules, punctuation constraints, and standardized terminology. |

---

## Section 1: Master Academic & Technical Writing Standard
*Extracted verbatim from `Project_Report/writing_guidelines/SOLAR_HEMS_ACADEMIC_WRITING_MASTER.md`*

### 1.1 Project Scientific Core
**Core Pipeline:**
```
Forecast Ingestion
→ Uncertainty Quantification (k × σ)
→ Risk-Aware Decision
→ Dual Explanation (SHAP + Rule Logic)
→ Human-in-the-Loop
→ ESP32/IoT Actuation
```

**Key Mathematical Foundations:**
1. **Safe Solar Estimation:**
   $$S_{\text{safe}}(t) = \max(0, \hat{S}(t) - k \times \sigma_{\text{solar}}(t))$$

2. **Conservative Load Estimation:**
   $$L_{\text{safe}}(t) = \hat{L}(t) + k \times \sigma_{\text{load}}(t)$$

3. **Safe Net Surplus:**
   $$P_{\text{surplus}}(t) = S_{\text{safe}}(t) - L_{\text{safe}}(t)$$

4. **Decision Logic:**
   $$\text{Decision}(t) = \begin{cases} 
   \text{ALLOW}, & \text{if } P_{\text{surplus}}(t) \ge P_{\text{appliance}} \\
   \text{DENY}, & \text{otherwise (compute optimal deferral window } t^* \text{)}
   \end{cases}$$

### 1.2 Dual XAI Architecture (Strictly Decoupled Layers)
1. **Model-Level Explanation (SHAP):**
   - Implements `TreeExplainer` SHAP to quantify feature attribution (marginal contributions of lag variables, temperature, cloud cover, and temporal features).
   - Visualized via summary/beeswarm, waterfall, and force plots.
   - Answers: *"Why did the forecasting model output this specific predicted value?"*
2. **System-Level Explanation (Rule Engine):**
   - Implements rule-based, deterministic natural-language reasoning.
   - Explains safety margins ($k \times \sigma$), surplus deficits, scheduling trade-offs, and ALLOW/DENY rationale.
   - Answers: *"Why did the energy management system accept, defer, or reject this appliance request?"*

> **Critical Boundary:** These two explanation layers answer fundamentally different questions and **MUST NEVER** be merged into a single reasoning narrative. SHAP explains model predictions; the rule engine explains system decisions based on constraints. Never write sentences that incorrectly combine feature attribution with scheduling causality.

### 1.3 Style and Human-Written Dynamics
- **Natural Sentence-Length Variation:** Balance concise statements with technically detailed clauses.
- **Syntactic Diversity:** Do not begin every sentence with the grammatical subject. Technical clauses, physical conditions, temporal dependencies, and mathematical constraints should naturally lead sentences.
- **Avoid Mechanical Templates:**
  - Eliminate repetitive contrast templates (*"While X improves accuracy, Y reduces complexity"*, *"not just X, but Y"*, *"X rather than Y"*).
  - Eliminate automatic three-item adjective lists (*"efficient, scalable, and robust"*) unless each property is independently justified.
  - Eliminate habitual trailing participial phrases (*"demonstrating..."*, *"highlighting..."*, *"reflecting..."*) after every factual statement.
- **Eliminate Generic Openings:** Never open with *"In recent years,"*, *"It is well known that,"*, *"In this section, we present,"*, or *"As energy demand grows."* Start immediately with technical substance.
- **Prohibited Buzzwords:** Do not use *groundbreaking, revolutionary, cutting-edge, seamless, paradigm shift, delve into, crucial, robust and efficient, highlights the importance of, underscores*.
- **Punctuation & Syntax:** Use clean punctuation. **Do not use em dashes.** Avoid excessive semicolons and colon-heavy constructions.
- **Paragraph Transitions:** Do not begin consecutive paragraphs with *Moreover, Furthermore, Additionally, Consequently, Overall*.
- **Conclusions:** Must not merely repeat introductions. State what was actually done, what the evidence shows, and what remains open.

### 1.4 Methodological Honesty & Dataset Guardrails
1. **UCI Load Dataset Disclosure:**
   - The historical load dataset is the **UCI Individual Household Electric Power Consumption dataset**, originating from **Sceaux, France (2006–2010)**.
   - Never state or imply that the UCI load dataset originates from Bangladesh. It is an open benchmark used for methodological validation.
2. **Bangladesh Hardware Case Study:**
   - The local Bangladesh hardware work is a complementary real-world case study and physical prototype validation using the actual project hardware.
   - Do not merge this provenance with the UCI dataset.
3. **Temporal Alignment Disclosure:**
   - The UCI load data and Bangladesh (Kaliakair) solar data are **NOT** a single physically co-located microgrid measurement.
   - They represent a synthetic chronological pairing aligned using temporal characteristics (hour-of-day, month, day-type).
   - Never imply that the datasets were jointly measured from one physical household or microgrid.
4. **General Data Provenance Rule:** State dataset origins honestly. Never imply shared geographic or physical origins unless true.
5. **Target Leakage Narrative Rules:**
   - **Solar:** Solar forecasting must use forecast meteorological variables (cloud cover, temperature, humidity, wind speed). Never describe GTI-derived circular information as a predictive feature if GTI was used to derive the target label.
   - **Load:** Future load forecasting must use historical lag features ($P_{t-1}, P_{t-24}$) and calendar variables. Never imply that simultaneous future Voltage or Global_intensity measurements are available at prediction time.
6. **Implementation Status Discipline:**
   - Never describe a component as *implemented, tested, validated,* or *deployed* unless confirmed by actual codebase evidence.
   - Use *designed, proposed,* or *simulated* when appropriate, or insert `[information required: implementation status]` rather than guessing upward.
7. **Epistemic Discipline:**
   - Never claim absolute outcomes (*"completely eliminates grid consumption"*, *"guarantees 100% accuracy"*).
   - Use evidence-grounded phrasing (*"empirical results indicate a reduction in unbudgeted grid import under safety multiplier k"*, *"the uncertainty interval captures observed variability within calibrated empirical coverage"*).

---

## Section 2: Academic Claim & Scientific Integrity Rules
*Extracted verbatim from `Project_Report/writing_guidelines/ACADEMIC_CLAIM_RULES.md`*

### 2.1 Hierarchy of Claims
Every claim made in academic discourse must belong to one of four verifiable tiers:
1. **Empirical Evidence Claim:** Supported by direct benchmark metric tables, residual distributions, or hardware oscilloscope/serial logs generated in this project.
2. **Cited Literature Claim:** Supported by a verified citation in `references/literature.bib`.
3. **Mathematical Derivation Claim:** Supported by formal algebraic, statistical, or optimization formulation (e.g., pinball loss, coverage rate, break-before-make timing).
4. **Explicit Analytical Hypothesis / Limitation:** Clearly disclosed as an open challenge, simplifying assumption, or bounded scope.

### 2.2 Prohibited Claim Patterns & Corrections
| Prohibited Pattern | Why It Violates Academic Integrity | Corrected Formulation |
| :--- | :--- | :--- |
| *"Our model achieves 100% optimal solar utilization."* | Overstates heuristic performance; ignores physical switching losses and unexpected irradiance drops. | *"The proposed risk-aware decision engine improves safe solar self-consumption while bounding unexpected grid reliance under forecast uncertainty."* |
| *"Existing literature completely fails to consider uncertainty / hardware integration."* | Broad, unhedged overstatement; the reviewed literature corpus is bounded and audited from extraction records. | *"Within the reviewed 58-paper literature corpus, existing studies predominantly treat forecasting, uncertainty quantification, and physical IoT actuation in isolated silos."* |
| *"All prior HEMS works use flawed datasets."* | Overgeneralization. Prior works evaluate on specific regional benchmarks. | *"Among the evaluated empirical studies in this corpus, several benchmarks rely on point forecasts or simulation environments that do not model edge hardware constraints."* |
| *"Our prototype delivers genuine solar power."* | Inaccurate; the prototype uses a grid-derived representation to validate transfer switching. | *"The prototype implements transfer-switching logic across independent source banks to validate risk-aware allow/deny actuation."* |
| *"The load model forecasts regional Bangladesh consumption."* | Inaccurate; the load model is trained on the UCI benchmark dataset (Sceaux, France). | *"The load forecasting pipeline is validated on the benchmark UCI dataset for assessing forecasting outputs and risk-aware transfer-switching logic under observed seasonal variation in the respective datasets (not a co-located real-world pairing)."* |

### 2.3 Corpus-Bounded Literature Wording Rules
Because this literature review is conducted across a defined corpus of 58 peer-reviewed papers with distinct verification tiers:
1. **Never Make Universal Literature Claims:** Do not write *"The literature lacks..."*, *"No previous study has..."*, or *"Existing systems never consider..."*.
2. **Always Use Corpus-Bounded Qualifiers:** Write:
   - *"Within the reviewed 58-paper literature corpus,..."*
   - *"Among the primary core studies surveyed,..."*
   - *"A recurring limitation identified across the reviewed HEMS literature is..."*
3. **Respect Verification Tiers:**
   - For the **Literature Corpus** ($N=58$), properties and stated limitations reflect extraction database records.
   - For **Tier 2 papers** ($N=51$), claims reflect Crossref-verified DOIs and audited structured extractions; do not claim full-text experimental re-verification.

---

## Section 3: Anti-Hallucination & Provenance Guardrails
*Extracted verbatim from `Project_Report/writing_guidelines/ANTI_HALLUCINATION_RULES.md`*

### 3.1 Zero-Tolerance Guardrails
1. **No Inferred Authorship or Venues:** Never guess journal names, publication years, or author lists. Every citation must match the verified entry in `references/literature.bib`.
2. **No Fabricated Numerical Results:** Never state an accuracy, R², MAE, coverage percentage, or energy-saving figure for an external paper or our project unless verified directly from evaluated data.
3. **No Phantom Limitations:** Never invent limitations to make our work look superior. If an author did not state a limitation, frame the challenge strictly as our comparative analytical gap.
4. **No Reverse Architecture Leaks:** Never assign our project's modules, sensor chips, or protocols (e.g. FastAPI, ESP32 FreeRTOS, ACS712) to external literature unless independently evaluated by that paper.
5. **Missing Information Discipline:** If a quantitative value or implementation detail is missing, insert `[information required: ...]` and continue with available evidence. Do not guess upward.

### 3.2 4-Point Verification Checklist
Before any statement about a paper is written into text:
- [ ] 1. Is the publication canonical DOI active and cataloged?
- [ ] 2. Did the authors explicitly evaluate the named algorithm/hardware in the cited work?
- [ ] 3. Is the stated limitation source-grounded (author-stated) or project-analytical?
- [ ] 4. Is the paper classified with its accurate verification level (Tier 1 vs Tier 2)?

---

## Section 4: IEEE Citation & Referencing Rules
*Extracted verbatim from `Project_Report/writing_guidelines/IEEE_CITATION_RULES.md`*

### 4.1 In-Text Citation Syntax & Discipline
1. **Numeric Brackets:** Citations must appear within square brackets aligned with punctuation:
   - Correct: `...as demonstrated by Devanathan et al. [2].`
   - Correct: `...in previous studies [4], [7], [12]–[15].`
   - Incorrect: `...as demonstrated by [Devanathan2025]` or `(Devanathan et al., 2025)`.
2. **Grammatical Integration:**
   - Direct author mention: `Nejati Amiri et al. [1] proposed...`
   - Indirect thematic attribution: `Deep reinforcement learning has been explored for microgrid management [1], [4], [5].`
   - Do not use citation numbers as nouns unless grammatically fluent (*prefer "In [3], Yuan et al. presented..." over "[3] presented..."*).
3. **Citation Support Discipline:** Citations must specifically support the assertion being made. Never cite a paper for a method or capability not supported by verified evidence.

### 4.2 Multi-Author Formatting Rules
- **1 Author:** `Brester [18]`
- **2 Authors:** `Verdone and Panella [14]`
- **3 or More Authors:** `Nejati Amiri et al. [1]` (Use *et al.* consistently in italic font).

### 4.3 BibTeX & Provenance Requirements
Every entry in `references/literature.bib` must contain:
- `author`: Complete author list formatted as `Last, First and Last, First`
- `title`: Enclosed in double braces `{{Exact Title}}`
- `journal` or `booktitle`: Full official name of publication venue
- `year`: 4-digit publication year
- `publisher`: Official publisher name
- `doi`: Clean canonical DOI (e.g., `10.1109/access.2025.3601722`)
- `url`: Direct canonical URL (`https://doi.org/...`)
- `note`: Internal provenance and verification tier metadata (Tier 1 vs. Tier 2)

---

## Section 5: LaTeX Formatting & Typesetting Standards
*Extracted verbatim from `Project_Report/writing_guidelines/LATEX_RULES.md`*

### 5.1 Table Design & Standards
1. **Publication Quality (`booktabs` style):** Use `\toprule`, `\midrule`, and `\bottomrule`. Never use vertical rules (`|`) in formal final journal/thesis tables.
2. **Column Alignment & Width Control:** Use explicit paragraph column widths (`p{3.5cm}`) or `tabularx` (`X` columns) for text-heavy synthesis tables to prevent page overflow. Align numeric columns on decimal points or center them cleanly.
3. **Table Numbering & Captions:** Captions must be self-contained, descriptive, and placed above the table environment (`\caption{...}\label{tab:...}`).

### 5.2 Mathematical Notation & Equation Layout
- Subscripts: Text labels in roman font ($S_{\text{safe}}$, $\sigma_{\text{load}}$).
- Vectors and Matrices: Boldface ($\mathbf{x}_t$, $\mathbf{W}$).
- Number equations sequentially (`\begin{equation} ... \end{equation}`).

### 5.3 Figure & Plot Embedding
- Vector graphics preferred (`.pdf`, `.eps`) for diagrams, line charts, and boxplots.
- High-resolution raster (`.png`, minimum 300 DPI) for SHAP summary plots and photographic hardware setups.

---

## Section 6: Literature Review Writing Rules
*Extracted verbatim from `Project_Report/writing_guidelines/LITERATURE_REVIEW_RULES.md`*

### 6.1 Fundamental Literature Synthesis Principles
1. **Thematic Synthesis Over List-Making:** The literature review must synthesize concepts across thematic pillars (HEMS scheduling paradigms, solar forecasting, residential load forecasting, uncertainty quantification, explainable AI, embedded IoT). Never write sequential paper-by-paper summaries (*e.g., "P01 did this. P02 did that"*).
2. **Tripartite Claim Separation:** For every literature claim, strictly maintain and separate:
   - **A. Paper Fact:** What the source study actually implemented, evaluated, and concluded.
   - **B. Author-Stated Limitation / Future Work:** What the authors themselves explicitly stated or disclosed.
   - **C. Project Analytical Gap:** Our evidence-based comparative evaluation explaining why the prior work does not resolve our research problem.
3. **No Phantom Limitations:** Never invent limitations to make our work look superior.
4. **No Reverse Architecture Leaks:** Never assign our project's modules, sensor chips, or protocols (FastAPI, ESP32 FreeRTOS, ACS712) to external literature unless independently evaluated by that paper.

---

## Section 7: Academic Writing Style & Lexicon Standards
*Extracted verbatim from `Project_Report/writing_guidelines/WRITING_STYLE_GUIDE.md`*

### 7.1 Terminology & Mathematical Symbol Standards
| Concept | Standard Term | Disallowed / Inaccurate Terms |
| :--- | :--- | :--- |
| Forecast Dispersion / Margin | $\sigma_{\text{solar}}, \sigma_{\text{load}}$, Safety Margin $k \times \sigma$ | "Arbitrary buffer", "Guess factor" |
| Uncertainty Quantification | Quantile Regression, Conformal Prediction, Conditional Value-at-Risk (CVaR) | "Random bounds" |
| Explainability Layer | SHAP (TreeExplainer), Local Feature Attribution, Rule-Based Natural Language Reasoning | "Black-box decoder" |
| Decision Output | Safe Surplus $P_{\text{surplus}}(t)$, Binary ALLOW/DENY, Recommended Schedule Slot $t^*$ | "Automated blind switch" |
| Hardware Telemetry | Direct HTTP/HTTPS REST Ingest (`/ingest`) and Polling (`/api/device/status`) | "MQTT broker", "MQTT telemetry" |
| AC Energy Sensing | Analog ADC1 Sampling (ACS712 Current + ZMPT101B Voltage) | "Direct mains breadboard" |

### 7.2 Prohibited AI Tropes and Buzzwords
- **No Em Dashes:** The prose must completely avoid em dashes (`—`). Use commas, parentheses, or separate sentences.
- **Banned Buzzwords:** *groundbreaking, revolutionary, cutting-edge, seamless, paradigm shift, delve into, crucial, robust and efficient, highlights the importance of, underscores*.
- **No Consecutive Mechanical Transitions:** Never start back-to-back paragraphs with *Moreover, Furthermore, Additionally, Consequently, Overall*.
