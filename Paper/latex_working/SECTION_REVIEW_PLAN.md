# IEEE IoTJ Section-by-Section Review & De-duplication Master Plan

**Target Venue:** IEEE Internet of Things Journal (IEEE IoTJ)  
**Goal:** Eliminate redundant repetition, tighten academic rigor, align with IoTJ expectations (8–10 page target density), and ensure zero factual contradictions.  
**Rule of Thumb:** Every fact, metric, and disclaimer has **one primary home** in the paper; all other mentions are brief qualitative references.

---

## Master Checklist

- [x] **Phase 1: Abstract & Section I (Introduction)**
  - [x] Abstract: Tighten narrative, ensure clean quantitative headlines without bloat.
  - [x] Intro Flaws: Keep 4 literature gaps conceptual; do not copy-paste full mathematical derivations.
  - [x] Contribution Bullets: Remove dense micro-number dump ($1.71 \times 10^{-13}$, $10.2\times$, full CIs); state *what* was contributed and its high-level scientific impact.
  - [x] Remove repeated defensive disclaimers (e.g. UL 1008 citations) from Intro.

- [x] **Phase 2: Section II (Related Work)**
  - [x] De-duplicate with Section I: Shift from reiterating "four flaws" to a critical taxonomy of existing literature.
  - [x] Ensure proper positioning in IEEE IoTJ landscape (edge energy management, IoT sensor networks, ML in smart homes).
  - [x] Check Table I (Literature Comparison) to ensure text interprets major gaps rather than reciting table rows.

- [x] **Phase 3: Section IV (System Architecture - `04_system_architecture.tex`)**
  - [x] Subsystems: Clear 3-tier / 7-subsystem delineation.
  - [x] Load Tiers: Keep modeled domestic loads (1.20, 0.75, 0.15, 0.70 kW) and note benchmark tiers (0.10, 0.30, 0.50, 1.20 kW); clarify single 60 W fan benchtop reality once.
  - [x] Remove redundant repeated disclaimers on relay certifications and SolarMate authority.

- [x] **Phase 4: Sections V & VI (Forecasting Models & Uncertainty Engine)**
  - [x] Mathematical Rigor: Keep clean formulations ($\mathbf{x}_{\text{solar}} \in \mathbb{R}^7$, $\mathbf{x}_{\text{load}} \in \mathbb{R}^{16}$).
  - [x] Eliminate repeated philosophical essays on Ohm's law and pyranometer arithmetic.
  - [x] Streamline condition-stratified dispersion introduction and avoid defensive repetitions.

- [x] **Phase 5: Section VII (Explainable AI - `07_explainable_ai.tex`)**
  - [x] Layer 1 (TreeSHAP): Mathematical additivity and physical diurnal alignment.
  - [x] Layer 2 (LLM / SolarMate): Definitive statement on read-only advisory role; standard IEEE typography.

- [x] **Phase 6: Section VIII (Hardware Implementation - `08_hardware_implementation.tex`)**
  - [x] ESP32 Core 0 vs Core 1 FreeRTOS task pinning cleanly structured.
  - [x] Clean boundary established: methodology focuses on four-stage calibration state machine and BBM sequence logic.
  - [x] Empirical test values ($1.40\%$ residual, fan readings) moved to their authoritative home in Section IV-E.

- [x] **Phase 7: Section IX (Results & Discussion - `09_results_discussion.tex`)**
  - [x] Converted repetitive paragraph-opening bold headers to standard IEEE academic italics.
  - [x] Empirical metrology calibration and benchtop load measurements given an authoritative primary home.
  - [x] Text interprets scientific trends, $R^2$ gains, and error trade-offs with high information density.

- [x] **Phase 8: Sections X & XI (Limitations, Conclusion & References)**
  - [x] Section X (Limitations): Concise, honest, thematic boundaries without re-deriving calibration formulas; added SolarMate LLM latency & safety decoupling.
  - [x] Section XI (Conclusion & Data Availability): High-level architectural synthesis, future roadmap (BESS, conformal prediction, IEEE 1547 switchgear), and comprehensive Data & Code Availability statement in consistent IEEE italic style.
  - [x] References & Citations: Exactly 54 references verified, active, correctly formatted in IEEEtran style, and 100% matched between .tex, .bib, and .bbl (0 missing, 0 uncited).

---

## Execution Progress Tracker
* **Current Stage:** All Phases (1 through 8) Complete!
* **Status:** Complete Master Review and De-duplication achieved across all sections (Abstract to References). Ready for final submission artifact packaging.
