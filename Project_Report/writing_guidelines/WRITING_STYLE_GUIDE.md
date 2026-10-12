# Academic Writing Style Guide

> **Precedence Notice:** This document is governed by `SOLAR_HEMS_ACADEMIC_WRITING_MASTER.md`. If any conflict exists, the master writing skill takes absolute precedence.

**Project:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework  
**Target Format:** Engineering / Computer Science Academic Thesis & IEEE Journal Article  
**Citation Standard:** IEEE Transactions Style (Numeric brackets `[1]`, `[2]–[4]`)

---

## 1. Core Writing Tone & Style Principles

1. **Natural IEEE / Elsevier Engineering Tone:** Write with the technical rigor and precision of a meticulous graduate researcher in smart-grid and energy systems.
2. **Elimination of Generic AI Filler:** Avoid formulaic, repetitive, or generic AI prose.
3. **Sentence & Syntax Diversity:** 
   - Apply natural variation in sentence length (balancing concise assertions with technically detailed compound clauses).
   - Avoid starting every sentence with the grammatical subject; lead naturally with technical conditions, physical constraints, or temporal dependencies.
4. **Banned Generic Openings:** Never begin sections or paragraphs with:
   - *"In recent years,"*
   - *"It is well known that,"*
   - *"In this section, we present,"*
   - *"As energy demand grows,"*
5. **Forbidden Buzzwords:** Do not use:
   - *groundbreaking, revolutionary, cutting-edge, seamless, paradigm shift, delve into, crucial, robust and efficient, highlights the importance of, underscores*
6. **Prohibited Contrast & Triplet Templates:**
   - Avoid mechanical contrast templates (*"While X improves accuracy, Y reduces complexity"*, *"not just X, but Y"*, *"X rather than Y"*).
   - Avoid automatic three-item adjective lists (*"efficient, scalable, and robust"*) unless each property is independently justified and necessary.
   - Do not habitually append trailing participial phrases (*"demonstrating..."*, *"highlighting..."*, *"reflecting..."*) after every factual statement.
7. **Punctuation Rules:**
   - Use clean, standard punctuation.
   - **Do not use em dashes.**
   - Avoid excessive semicolons and colon-heavy constructions.
8. **Paragraph Transitions:** Do not begin consecutive paragraphs with *Moreover, Furthermore, Additionally, Consequently, Overall*.

---

## 2. Terminology & Mathematical Symbol Standards

| Concept | Standard Term | Disallowed / Inaccurate Terms |
| :--- | :--- | :--- |
| Forecast Dispersion / Margin | $\sigma_{\text{solar}}, \sigma_{\text{load}}$, Safety Margin $k \times \sigma$ | "Arbitrary buffer", "Guess factor" |
| Uncertainty Quantification | Quantile Regression, Conformal Prediction, Conditional Value-at-Risk (CVaR) | "Random bounds" |
| Explainability Layer | SHAP (TreeExplainer), Local Feature Attribution, Rule-Based Natural Language Reasoning | "Black-box decoder" |
| Decision Output | Safe Surplus $P_{\text{surplus}}(t)$, Binary ALLOW/DENY, Recommended Schedule Slot $t^*$ | "Automated blind switch" |
| Hardware Telemetry | Direct HTTP/HTTPS REST Ingest (`/ingest`) and Polling (`/api/device/status`) | "MQTT broker", "MQTT telemetry" |
| AC Energy Sensing | Analog ADC1 Sampling (ACS712 Current + ZMPT101B Voltage) | "Direct mains breadboard" |
