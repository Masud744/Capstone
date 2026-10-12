# Literature Review Writing Rules

> **Precedence Notice:** This document is governed by `SOLAR_HEMS_ACADEMIC_WRITING_MASTER.md`. If any conflict exists, the master writing skill takes absolute precedence.

**Target Document:** Thesis Chapter 2 / Journal Article Related Work  
**Approach:** Evidence-Based Thematic Synthesis (NOT chronological or disconnected paper summaries)

---

## 1. Fundamental Literature Synthesis Principles

1. **Thematic Synthesis Over List-Making:** The literature review must synthesize concepts across thematic pillars (HEMS scheduling paradigms, solar forecasting, residential load forecasting, uncertainty quantification, explainable AI, embedded IoT). Never write sequential paper-by-paper summaries (*e.g., "P01 did this. P02 did that"*).
2. **Tripartite Claim Separation:** For every literature claim, strictly maintain and separate:
   - **A. Paper Fact:** What the source study actually implemented, evaluated, and concluded.
   - **B. Author-Stated Limitation / Future Work:** What the authors themselves explicitly stated or disclosed.
   - **C. Project Analytical Gap:** Our evidence-based comparative evaluation explaining why the prior work does not resolve our research problem.
3. **No Phantom Limitations:** Never invent limitations to make our work look superior.
4. **No Reverse Architecture Leaks:** Never assign our project's modules, sensor chips, or protocols (FastAPI, ESP32 FreeRTOS, ACS712) to external literature unless independently evaluated by that paper.

---

## 2. Dataset Provenance & Narrative Guardrails

- **UCI Household Load Dataset:** Disclose that the load forecasting model uses the benchmark UCI dataset originating from **Sceaux, France (2006–2010)**. Never imply regional Bangladesh origin.
- **Bangladesh Solar Dataset:** Disclose that the solar data originates from Open-Meteo for **Kaliakair, Bangladesh**.
- **Temporal Alignment Disclosure:** Disclose that the UCI load and Kaliakair solar datasets are **not** a single physically co-located microgrid measurement, but a synthetic chronological pairing aligned via temporal characteristics (hour-of-day, month, day-type).
- **Target Leakage Boundaries:**
  - Solar models must be described using forecast meteorological variables (cloud cover, temperature, humidity, wind speed), not GTI if GTI derived the target.
  - Load models must be described using historical lag features ($P_{t-1}, P_{t-24}$) and calendar variables, never future simultaneous voltage/current.

---

## 3. Corpus-Bounded Wording & Verification Tier Rules

1. **Corpus Boundary Principle:**
   - Because our literature review is based on a defined 58-paper corpus, never make sweeping universal claims about "all existing research" or "the entire body of literature."
   - Always frame gap claims with bounded qualifiers:
     - *"Within the reviewed literature corpus, the following recurring limitations were identified..."*
     - *"Across the 24 primary core studies analyzed,..."*
     - *"Among the surveyed empirical forecasting benchmarks,..."*
2. **Verification Tier Discipline:**
   - **DOI/Metadata Verified & Extraction Audited (Literature, $N=7$):** Papers with full-text primary source data and measurement verification (`P02, P42, P43, P44, P45, P47, P51`). Deep granular citations of experimental details are permitted.
   - **Tier 2 (Internal Audited, $N=51$):** Papers with Crossref-verified DOIs and structured extraction audits (`P01, P03–P41, P46, P48–P50, P52–P58`). Citations must adhere strictly to the audited problem, methodology, dataset, and limitation fields in `Structured_Literature_Extraction_Table.xlsx`.

