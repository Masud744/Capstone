# Academic Claim & Scientific Integrity Rules

> **Precedence Notice:** This document is governed by `SOLAR_HEMS_ACADEMIC_WRITING_MASTER.md`. If any conflict exists, the master writing skill takes absolute precedence.

---

## 1. Hierarchy of Claims

Every claim made in academic discourse must belong to one of four verifiable tiers:

1. **Empirical Evidence Claim:** Supported by direct benchmark metric tables, residual distributions, or hardware oscilloscope/serial logs generated in this project.
2. **Cited Literature Claim:** Supported by a verified citation in `Project_Report/references/literature.bib`.
3. **Mathematical Derivation Claim:** Supported by formal algebraic, statistical, or optimization formulation (e.g., pinball loss, coverage rate, break-before-make timing).
4. **Explicit Analytical Hypothesis / Limitation:** Clearly disclosed as an open challenge, simplifying assumption, or bounded scope.

---

## 2. Implementation Status & Epistemic Discipline

1. **Implementation Status Discipline:**
   - Never describe a component as *implemented, tested, validated,* or *deployed* unless confirmed by actual project codebase evidence.
   - If status is unclear, use *designed, proposed,* or *simulated*, or insert `[information required: implementation status]` rather than guessing upward.
2. **Epistemic Discipline:**
   - Never claim absolute outcomes (*"completely eliminates grid consumption"*, *"guarantees 100% accuracy"*).
   - Use evidence-grounded phrasing (*"empirical results indicate a reduction in unbudgeted grid import under safety multiplier k"*, *"the uncertainty interval captures observed variability within calibrated empirical coverage"*).
3. **No Invented Metrics:**
   - Never invent RMSE, MAE, R², coverage percentages, calibration errors, hardware specifications, hyperparameters, latencies, or energy savings.
   - If a quantitative value is missing, insert `[information required: exact metric or result]` and continue with available evidence.

---

## 3. Prohibited Claim Patterns & Corpus-Bounded Literature Standards

| Prohibited Pattern | Why It Violates Academic Integrity | Corrected Formulation |
| :--- | :--- | :--- |
| *"Our model achieves 100% optimal solar utilization."* | Overstates heuristic performance; ignores physical switching losses and unexpected irradiance drops. | *"The proposed risk-aware decision engine improves safe solar self-consumption while bounding unexpected grid reliance under forecast uncertainty."* |
| *"Existing literature completely fails to consider uncertainty / hardware integration."* | Broad, unhedged overstatement; the reviewed literature corpus is bounded and audited from extraction records. | *"Within the reviewed 58-paper literature corpus, existing studies predominantly treat forecasting, uncertainty quantification, and physical IoT actuation in isolated silos."* |
| *"All prior HEMS works use flawed datasets."* | Overgeneralization. Prior works evaluate on specific regional benchmarks. | *"Among the evaluated empirical studies in this corpus, several benchmarks rely on point forecasts or simulation environments that do not model edge hardware constraints."* |
| *"Our prototype delivers genuine solar power."* | Inaccurate; the prototype uses a grid-derived representation to validate transfer switching. | *"The prototype implements transfer-switching logic across independent source banks to validate risk-aware allow/deny actuation."* |
| *"The load model forecasts regional Bangladesh consumption."* | Inaccurate; the load model is trained on the UCI benchmark dataset (Sceaux, France). | *"The load forecasting pipeline is validated on the benchmark UCI dataset for assessing forecasting outputs and risk-aware transfer-switching logic under observed seasonal variation in the respective datasets (not a co-located real-world pairing)."* |

---

## 4. Corpus-Bounded Literature Wording Rules

Because this literature review is conducted across a defined corpus of 58 peer-reviewed papers with distinct verification tiers:
1. **Never Make Universal Literature Claims:** Do not write *"The literature lacks..."*, *"No previous study has..."*, or *"Existing systems never consider..."*.
2. **Always Use Corpus-Bounded Qualifiers:** Write:
   - *"Within the reviewed 58-paper literature corpus,..."*
   - *"Among the primary core studies surveyed,..."*
   - *"A recurring limitation identified across the reviewed HEMS literature is..."*
3. **Respect Verification Tiers:**
   - For the **Literature Corpus** ($N=58$), properties and stated limitations reflect extraction database records (not independently full-text verified).
   - For **Tier 2 papers** ($N=51$), claims reflect Crossref-verified DOIs and audited structured extractions; do not claim full-text experimental re-verification.

