# Solar-Aware HEMS Academic & Technical Writing

> **Canonical Writing Authority:** This document serves as the primary and supreme writing standard for all research paper sections, capstone report chapters, literature review synthesis, methodology descriptions, results and discussions, limitations, and conclusions for the project:  
> **"Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework"**  
> If any conflict exists between this document and any other guideline file, this master writing standard takes absolute precedence.

---

## 1. Project Scientific Core

### Core Pipeline
```
Forecast Ingestion
→ Uncertainty Quantification (k × σ)
→ Risk-Aware Decision
→ Dual Explanation (SHAP + Rule Logic)
→ Human-in-the-Loop
→ ESP32/IoT Actuation
```

### Key Mathematical Foundations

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

### Dual XAI Architecture (Strictly Decoupled Layers)

1. **Model-Level Explanation (SHAP):**
   - Implements `TreeExplainer` SHAP to quantify feature attribution (marginal contributions of lag variables, temperature, cloud cover, and temporal features).
   - Visualized via summary/beeswarm, waterfall, and force plots.
   - Answers: *"Why did the forecasting model output this specific predicted value?"*

2. **System-Level Explanation (Rule Engine):**
   - Implements rule-based, deterministic natural-language reasoning.
   - Explains safety margins ($k \times \sigma$), surplus deficits, scheduling trade-offs, and ALLOW/DENY rationale.
   - Answers: *"Why did the energy management system accept, defer, or reject this appliance request?"*

> [!CRITICAL]
> **Dual Explanation Boundary:** These two explanation layers answer fundamentally different questions and **MUST NEVER** be merged into a single reasoning narrative. SHAP explains model predictions; the rule engine explains system decisions based on constraints. Never write sentences that incorrectly combine feature attribution with scheduling causality.

---

## 2. Style and Human-Written Dynamics

The writing must follow a rigorous, natural engineering research style typical of premier IEEE and Elsevier energy and smart-grid publications (e.g., *IEEE Transactions on Smart Grid*, *Applied Energy*), free from generic AI filler:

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

---

## 3. Methodological Honesty & Dataset Guardrails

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
4. **General Data Provenance Rule:**
   - State dataset origins honestly. Never imply shared geographic or physical origins unless true.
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

## 4. Section-Specific Writing Scope

- **Introduction:** Technical context, vulnerability of point-forecast HEMS, research gap, and proposed risk-aware explainable framework.
- **Related Work / Background:** Thematic synthesis of prior approaches, methodological limitations, and structural literature gaps.
- **System Architecture / Methodology:** Subsystem architecture, formal mathematical formulation, operational inputs/outputs, failure modes prevented.
- **Hardware & IoT:** ESP32 edge node, metrology sampling, physical isolation, HTTP REST communication, relay logic, break-before-make timing.
- **Results & Discussion:** Actual empirical metrics, coverage trade-offs, XAI visualizations, strict distinction between implemented, simulated, and future work.
- **Limitations:** Dataset provenance, sensor calibration tolerances, model assumptions, threats to validity.
- **Conclusion:** Synthesis of empirical findings, actual contributions, remaining open challenges, future research directions.

---

## 5. Structural Writing Logic

Follow this logical progression in technical exposition:
1. Context $\rightarrow$ 2. Technical problem $\rightarrow$ 3. Existing approaches $\rightarrow$ 4. Remaining gaps $\rightarrow$ 5. Proposed contribution $\rightarrow$ 6. Architecture overview $\rightarrow$ 7. Component-level technical depth $\rightarrow$ 8. Evidence and evaluation $\rightarrow$ 9. Implemented vs. simulated vs. future clarification $\rightarrow$ 10. Honest limitations.

For component-level documentation, explicitly state:
- What the subsystem is
- Operational inputs and outputs
- Mathematical or algorithmic formulation
- Why it is necessary
- What practical failure mode it prevents

---

## 6. Metrics & Information Handling

- Never invent RMSE, MAE, R², coverage percentages, calibration errors, hardware specifications, hyperparameters, latencies, or energy savings.
- Use only actual project experimental results.
- If a quantitative value is uncomputed or missing, insert: `[information required: exact metric or result]` and continue with available evidence.
- For forecasting: report metrics actually computed on chronological test splits.
- For uncertainty: report empirical interval coverage against evaluated safety multiplier $k$.
- For risk decisions: report unbudgeted grid import reduction only if supported by evaluated data.

---

## 7. Literature Review Rules

- **Thematic Synthesis:** Structure literature into technical themes (HEMS scheduling, solar forecasting, load forecasting, uncertainty quantification, explainable AI, embedded IoT). Never write sequential paper-by-paper summaries.
- **Tripartite Claim Separation:** For every paper, strictly distinguish:
  - **A. Paper Fact:** What the source study actually implemented and evaluated.
  - **B. Author-Stated Limitation / Future Work:** Explicit constraints or extensions stated by the authors.
  - **C. Project Analytical Gap:** Our comparative evaluation of why the paper does not solve our research problem.
- **No Fabricated Limitations:** Never invent limitations to make our work look superior.
- **No Reverse Architecture Leaks:** Never assign our project's modules, sensor chips, or protocols to external literature.

---

## 8. IEEE Citation Discipline

- Use IEEE numeric bracketed citation style (`[1]`, `[2]–[4]`).
- Citations must specifically support the assertion being made; no decorative or unverified citations.
- Never cite a paper for a method or capability not supported by available evidence.
- Maintain a strict distinction between **Tier 1 (DOI/Metadata Verified & Extraction Audited)** and **Tier 2 (Internal Consistency Audited)** references.
