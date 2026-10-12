# Master Source-of-Truth Evidence Hierarchy

To guarantee scientific accuracy and prevent hallucinations or unverified assumptions across the Solar-Aware HEMS research documentation, this hierarchy establishes the authoritative precedence of all information sources in this repository.

---

## 1. Five-Tier Evidence Hierarchy

```
┌────────────────────────────────────────────────────────────────────────┐
│  Tier A: Empirical Ground Truth & Physical Measurements                │
│  (JSON/CSV experiment metrics, SHAP verification, DMM calibration)      │
├────────────────────────────────────────────────────────────────────────┤
│  Tier B: Master Methodological & System Specifications                  │
│  (PROJECT_MASTER_CONTEXT.md, BUILD_PLAN.md, docs/audit/ reports)       │
├────────────────────────────────────────────────────────────────────────┤
│  Tier C: Executable Implementation & Configuration                     │
│  (FastAPI backend, FreeRTOS firmware, React frontend, SQL schemas)     │
├────────────────────────────────────────────────────────────────────────┤
│  Tier D: Visual Artifacts & User Interface Renders                     │
│  (124 visual assets: SHAP plots, regression fits, UI screenshots)      │
├────────────────────────────────────────────────────────────────────────┤
│  Tier E: Interpretive Summaries & Literature Extraction Syntheses     │
│  (Structured_Literature_Extraction_Table.xlsx, high-level notes)       │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Detailed Tier Definitions & Grounding

### Tier A — Empirical Ground Truth & Physical Measurements
*The highest level of scientific authority in the repository. Numerical metrics and calibration factors must be cited directly from these files.*
- **ML Experiment Metrics:**
  - [`ml/solar/results/comparison_table.json`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/solar/results/comparison_table.json) / [`.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/solar/results/comparison_table.csv)
  - [`ml/load/results/comparison_table.json`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/load/results/comparison_table.json) / [`.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/load/results/comparison_table.csv)
- **Risk & Uncertainty Outputs:**
  - [`ml/risk_module/coverage_experiments/k_selection.json`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/risk_module/coverage_experiments/k_selection.json)
  - [`ml/risk_module/coverage_experiments/sigma_summary.json`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/risk_module/coverage_experiments/sigma_summary.json)
  - [`ml/risk_module/coverage_experiments/device_power_sensitivity.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/risk_module/coverage_experiments/device_power_sensitivity.csv)
  - [`ml/risk_module/coverage_experiments/synthetic_decision_matrix.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/risk_module/coverage_experiments/synthetic_decision_matrix.csv)
- **Explainable AI Verifications:**
  - [`ml/xai/shap_outputs/shap_verification.json`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/xai/shap_outputs/shap_verification.json)
  - [`ml/xai/shap_outputs/solar_feature_contributors.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/xai/shap_outputs/solar_feature_contributors.csv)
  - [`ml/xai/shap_outputs/load_feature_contributors.csv`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/xai/shap_outputs/load_feature_contributors.csv)
- **Hardware Calibration Bench Readings:**
  - [`firmware/README.md`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/README.md) (Measured $V_{\text{zero}}=2539.65$, $I_{\text{zero}}=2537.18$, $K_V=0.619060$, Walton WTF9M3 fan $60\text{W}$ reference)
- **Integration Test Execution:**
  - [`backend/tests/integration_results.json`](file:///home/shahriar-alom-masud/Capstone/capstone/backend/tests/integration_results.json) (42 passing unit/integration tests)

---

### Tier B — Master Methodological & System Specifications
*Authoritative design documents defining research goals, formulas, constraints, and audit reports.*
- **Methodology & Context:**
  - [`PROJECT_MASTER_CONTEXT.md`](file:///home/shahriar-alom-masud/Capstone/capstone/PROJECT_MASTER_CONTEXT.md)
  - [`BUILD_PLAN.md`](file:///home/shahriar-alom-masud/Capstone/capstone/BUILD_PLAN.md)
  - [`AGENTS.md`](file:///home/shahriar-alom-masud/Capstone/capstone/AGENTS.md)
- **Official System Audits (Reports 01–16):**
  - [`docs/audit/14_SYSTEM_LIMITATIONS_AND_ACADEMIC_DISCLOSURES.md`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/audit/14_SYSTEM_LIMITATIONS_AND_ACADEMIC_DISCLOSURES.md)
  - [`docs/audit/15_MASTER_SYSTEM_ARCHITECTURE_AND_DATAFLOW.md`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/audit/15_MASTER_SYSTEM_ARCHITECTURE_AND_DATAFLOW.md)
  - [`docs/audit/16_MASTER_EVIDENCE_INDEX_AND_VERIFICATION_MATRIX.md`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/audit/16_MASTER_EVIDENCE_INDEX_AND_VERIFICATION_MATRIX.md)
  - [`docs/audit/ml/`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/audit/ml/) (Reports 01–05)
  - [`docs/audit/system/`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/audit/system/) (Reports 06–10)
  - [`docs/audit/hardware/`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/audit/hardware/) (Reports 11–13)
- **Hardware & Calibration Methodology:**
  - [`docs/HARDWARE_CALIBRATION_METHODOLOGY.md`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/HARDWARE_CALIBRATION_METHODOLOGY.md)
  - [`docs/SMARTPROV_INTEGRATION_REPORT.md`](file:///home/shahriar-alom-masud/Capstone/capstone/docs/SMARTPROV_INTEGRATION_REPORT.md)

---

### Tier C — Executable Implementation & Configuration
*The actual source code driving the IoT embedded system, backend API, ML training routines, and frontend dashboard.*
- **Embedded Firmware:** [`firmware/`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/) (`firmware.ino`, `relay_controller.cpp`, `control_switches.cpp`, `electricity_meter.cpp`, `config.h`)
- **Backend API & Decision Engine:** [`backend/app/`](file:///home/shahriar-alom-masud/Capstone/capstone/backend/app/) (`main.py`, `services/decision_engine.py`, `services/energy_accounting.py`, `services/assistant.py`, `routers/`)
- **Database & Migrations:** [`backend/scripts/`](file:///home/shahriar-alom-masud/Capstone/capstone/backend/scripts/) (`create_tables.sql`, `migration_*.sql`)
- **Frontend Application:** [`frontend/src/`](file:///home/shahriar-alom-masud/Capstone/capstone/frontend/src/) (`App.tsx`, `components/`, `hooks/`, `utils/`)
- **ML Training Scripts:** [`ml/solar/scripts/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/solar/scripts/), [`ml/load/scripts/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/load/scripts/), [`ml/xai/scripts/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/xai/scripts/), [`ml/risk_module/scripts/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/risk_module/scripts/)

---

### Tier D — Visual Artifacts & User Interface Renders
*Generated visualizations, schematics, and live system screenshots providing visual validation of underlying algorithms and circuits.*
- **System Screenshots:** 20 dashboard renders in [`Screenshoots/`](file:///home/shahriar-alom-masud/Capstone/capstone/Screenshoots/)
- **Hardware Photos:** 4 prototype photos + 1 SmartProv photo in [`Screenshoots/`](file:///home/shahriar-alom-masud/Capstone/capstone/Screenshoots/)
- **Circuit Diagrams:** [`firmware/wiring_diagrams/circuit_image.svg`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/wiring_diagrams/circuit_image.svg)
- **ML & XAI Plots:** 96 generated plots in [`ml/solar/results/plots/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/solar/results/plots/), [`ml/load/results/plots/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/load/results/plots/), [`ml/xai/shap_outputs/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/xai/shap_outputs/), and [`ml/risk_module/coverage_experiments/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/risk_module/coverage_experiments/)

---

### Tier E — Interpretive Summaries & Literature Extraction Syntheses
*External literature database extractions, thematic matrices, and high-level analytical summaries.*
- **Literature Databases:**
  - [`Structured_Literature_Extraction_Table.xlsx`](file:///home/shahriar-alom-masud/Capstone/capstone/Structured_Literature_Extraction_Table.xlsx) (58 papers extracted)
  - [`Literature_Review_Master.xlsx`](file:///home/shahriar-alom-masud/Capstone/capstone/Literature_Review_Master.xlsx)
  - [`Final_Recommended_Candidate_Inventory.xlsx`](file:///home/shahriar-alom-masud/Capstone/capstone/Final_Recommended_Candidate_Inventory.xlsx)
- **Audit & Classification Matrices:**
  - [`Project_Report/audit/PAPER_CLASSIFICATION_MATRIX.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/audit/PAPER_CLASSIFICATION_MATRIX.md)
  - [`Project_Report/audit/CORE_PAPER_SELECTION_AUDIT.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/audit/CORE_PAPER_SELECTION_AUDIT.md)

---

## 3. Conflict Resolution & Arbitration Rules

When writing academic reports or resolving apparent inconsistencies, the following precedence rules **MUST** be strictly enforced:

1. **Empirical Metric Precedence:**
   If a narrative document (Tier B or E) mentions a rounded or obsolete metric that differs from an actual experiment output JSON/CSV (Tier A), **the Tier A file is the absolute authority**. (e.g. Random Forest Solar $R^2 = 0.954743$, Load $R^2 = 0.592867$).
2. **Implementation vs. Planning Precedence:**
   If an early design draft in Tier B mentions a feature that was not built or was replaced (e.g., MQTT/InfluxDB from Draft B vs. HTTPS/FastAPI/PostgreSQL in current system), **the Tier C executable implementation supersedes the historical plan**, and the change must be disclosed.
3. **No Project Claim Without Lower Tier Evidence:**
   Any claim in a higher interpretive layer (Tier E / future chapters) that lacks backing in Tiers A–C is considered unverified and **CANNOT BE STATED AS FACT**.
4. **Mandatory Conservative Reporting:**
   Where ambiguity exists regarding sensor precision, synthetic testing, or dataset co-location, the report must adopt the most conservative interpretation and cite the corresponding disclosure in [`Project_Report/audit/PROJECT_CLAIM_EVIDENCE_MAP.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/audit/PROJECT_CLAIM_EVIDENCE_MAP.md).

---

## 4. Distinction Between Primary Evidence and Derived Workspace Artifacts

To prevent circular reasoning or mistaking indexing documents for primary empirical truth, all workspace documents are strictly classified into two categories:

| Category | Definition | Included Files | Usage Authority |
|---|---|---|---|
| **Primary Empirical Evidence** | Authentic artifacts produced directly by code execution, ML training routines, hardware measurements, or photographic capture. | • ML metrics JSON/CSV (`comparison_table.json`, `sigma_summary.json`, `shap_verification.json`)<br>• Hardware logs & DMM measurements in `firmware/README.md`<br>• Source code (`firmware/`, `backend/`, `frontend/`)<br>• Visual plots in `Project_Report/figures/` | **Absolute Authority** (Ground truth for all metrics, numbers, and physical claims) |
| **Derived / Generated Workspace Artifacts** | Metadata indexes, mapping tables, and structural summaries compiled by the AI agent to organize and trace primary evidence. | • [`PROJECT_EVIDENCE_INDEX.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/audit/PROJECT_EVIDENCE_INDEX.md)<br>• [`PROJECT_CLAIM_EVIDENCE_MAP.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/audit/PROJECT_CLAIM_EVIDENCE_MAP.md)<br>• [`DATASET_METADATA_SUMMARY.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/source_context/dataset_evidence/DATASET_METADATA_SUMMARY.md)<br>• [`VISUAL_ASSET_MAPPING.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/source_context/screenshots_figures/VISUAL_ASSET_MAPPING.md)<br>• [`SOURCE_OF_TRUTH_HIERARCHY.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/audit/SOURCE_OF_TRUTH_HIERARCHY.md) | **Navigational & Auditing Tools Only** (Must never be cited as primary data sources; always cite the underlying Tier A/C/D file) |


