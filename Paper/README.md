# Research Paper Workspace: Solar-Aware HEMS

## Official Paper Title
**"Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework"**

---

## 1. Publication Target and Scope
- **Target Format:** IEEE Two-Column Journal Format (`IEEEtran.cls`, `journal` / `twocolumn` mode).
- **Target Length:** 12–20 pages.
- **Tone & Rigor:** High academic rigor, reproducible methodology, complete mathematical formulation, and transparent empirical disclosures.
- **Anti-Hallucination & Provenance Guarantee:** Zero fabricated claims, zero invented metrics, zero hallucinated citations/DOIs, and zero unverified hardware specifications.

---

## 2. Directory Structure and Workflow Phases

```
Paper/
├── README.md                                    # Master workspace guide & protocol
├── 00_Context_and_Audit/                        # Repository evidence inventory & baseline audit
├── 01_Literature_Review/                        # Thematic literature review & verified references (Phase 1)
├── 02_Research_Gap_and_Contributions/           # Formal research gaps, limitations & novelty claims (Phase 2)
├── 03_Research_Questions_and_Methodology/       # RQs, system architecture & mathematical formulation (Phase 3)
├── 04_Experimental_Setup/                       # Dataset provenance, edge testbed & evaluation protocols (Phase 4)
├── 05_Results_and_Discussion/                   # Predictive, uncertainty, XAI & IoT empirical results (Phase 5)
├── 06_Manuscript/                               # IEEE two-column LaTeX manuscript source and build files (Phase 6)
├── 07_References/                               # Verified BibTeX database, cross-checks & DOI audits (Phase 7)
├── 08_Figures_and_Tables/                       # Publication-grade vector/high-res figures and LaTeX tables (Phase 8)
├── 09_Verification_Reports/                     # Phase verification gates, claim traceability & checklists (Phase 9)
└── 10_Submission_Preparation/                   # IEEE compliance check, highlights & submission package (Phase 10)
```

---

## 3. Strict Operating Rules
1. **Phase-by-Phase Discipline:** Work progresses strictly one phase at a time (Phase 0 $\rightarrow$ Phase 1 $\rightarrow$ ... $\rightarrow$ Phase 10). Unattended multi-phase execution is strictly prohibited.
2. **Explicit Verification Gate:** Every phase concludes with a formal Verification Report and a hard stop. Explicit user approval is required before the next phase commences.
3. **Workspace Isolation:** Existing thesis documents (`Project_Report/final_report/`), presentations, and source code are strictly preserved in their original state. All paper-specific developments occur within `Paper/`.
4. **Claim-to-Evidence Traceability Chain:** For every section and claim, maintain strict traceability:
   $$\text{CLAIM} \longrightarrow \text{SOURCE/DATA} \longrightarrow \text{METHOD/IMPLEMENTATION} \longrightarrow \text{EVIDENCE/RESULT} \longrightarrow \text{PAPER STATEMENT}$$
5. **Continuous Final Report Alignment:** [`Project_Report/final_report/`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/final_report) serves as the primary reference across all 18 domains (motivation, research questions, architecture, datasets, solar formula, leakage removal, ML models, forecasting results, uncertainty calibration, Safe Surplus, scheduling, TreeSHAP, SolarMate boundary, ESP32 metrology, 300 ms BBM delay, SmartProv SoftAP, software security, and all 8 academic limitations).
6. **Primary Evidence Precedence:** While the project report is foundational, primary repository evidence (code, CSVs, model binaries, firmware tests) always takes precedence over draft typos or outdated text.

---

## 4. Master Project Scientific Guardrails (13 Core Facts)
1. **Load Dataset:** UCI Individual Household Electric Power Consumption dataset (Sceaux, France, 2006–2010; 34,168 raw records, 32,656 clean records).
2. **Solar Dataset:** Open-Meteo historical/reanalysis dataset (Kaliakair, Gazipur, Bangladesh, 2020–2026; 58,056 hourly records).
3. **Cross-Regional Synthetic Pairing:** The load and solar datasets are not temporally or geographically co-located; their synthetic pairing based on calendar features (176 unique common (hour, month) scenarios) is explicitly disclosed as a methodological evaluation testbed.
4. **Solar Target Leakage Remediation:** Global Tilted Irradiance (GTI) was used to construct the synthetic target power ($P_{\text{PV}}$) and must never be utilized as an input feature in predictive forecasting models.
5. **Load Target Leakage Remediation:** Contemporaneous physical metrology features (`Voltage` and `Global_intensity` [total current intensity in amperes]), contemporaneous sub-meterings (`Sub_metering_1`, `Sub_metering_2`, `Sub_metering_3`), and unshifted rolling lookahead are strictly excluded from the predictive load feature set $\mathcal{F}_{\text{load}}$. Predictive models rely exclusively on strictly causal autoregressive lags ($P_{t-1 \dots 168}$), `.shift(1)` rolling statistics, cyclical calendar features, and exogenous temperature ($T2M$). Crucially, ambient temperature ($T2M$) is legitimate exogenous meteorological information and is not target leakage.
6. **Chronological Splitting & Frozen Benchmark Metrics:** Load and solar evaluation strictly enforces chronological time-series holdout splitting (train 80%, test 20%), never randomized cross-validation. Frozen champion performance:
   - **Solar RF Champion ($N_{\text{test}} = 11,612$):** $\text{MAE} = 0.064134\text{ kW}$, $\text{RMSE} = 0.124356\text{ kW}$, $R^2 = 0.954743$, $\text{MAPE} = 49.42\%$.
   - **Load RF Champion ($N_{\text{test}} = 6,532$):** $\text{MAE} = 0.3321\text{ kW}$, $\text{RMSE} = 0.4838\text{ kW}$, $R^2 = 0.5929$, $\text{MAPE} = 42.59\%$.
7. **PV Physical Parameterization:** The physical solar array formulation models 5 monocrystalline panels (423 Wp each, $A = 2.42\text{ m}^2$, $\eta = 19\%$, $PR = 0.92$, total capacity 2.115 kWp).
8. **Heteroskedastic Uncertainty Quantification:** Uncertainty estimation employs empirical residual-based condition-bucketed standard deviations ($\sigma$) and asymmetric safety margins ($k\sigma$). Evaluated operating point $k=1.0$ yields 93.92% solar coverage and 81.50% solar utilization; $k=2.0$ yields 97.36% coverage and 70.13% utilization; $k=2.5$ yields 98.32% coverage and 64.75% utilization.
9. **Authoritative Decision Hierarchy:** Safe Surplus calculation and deterministic admission control logic remain authoritative for appliance decisions.
10. **Advisory Conversational AI:** SolarMate AI (LLM assistant) operates strictly in an advisory, read-only capacity and cannot directly actuate physical relays or override safety rules.
11. **Software Break-Before-Make Delay:** Software-enforced 300 ms break-before-make delay implemented using a blocking delay(300) call. This is not a certified hardware safety interlock.
12. **Metrology Calibration Boundaries:** ZMPT101B voltage metrology has a single-point calibrated gain ($K_V = 0.619060$ V/count). ACS712-20A current sensing relies on datasheet nominal sensitivity (0.100 V/A) without independent multi-point calibration.
13. **Weather Reanalysis Characteristics:** Open-Meteo historical/reanalysis data (ERA5-Land) used for offline training may produce smoother irradiance patterns than live NWP inputs and therefore limits deployment-level interpretation.
