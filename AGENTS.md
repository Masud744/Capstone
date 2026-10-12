# Agent Instructions

Before writing any code, read these two files in full:
1. `PROJECT_MASTER_CONTEXT.md` — project methodology, reasoning, formulas, and known issues. This explains *why* things are built this way.
2. `BUILD_PLAN.md` — the phase-by-phase build spec. This explains *what* to build, in what order, and what to save where.

## Rules

- Follow the phase order in `BUILD_PLAN.md` exactly (Phase 1 → 2 → 3 ... → 9). Do not skip ahead or reorder phases.
- Every phase in `BUILD_PLAN.md` ends with a **Verification Gate** — a checklist of things to actually check, not just run once. Do not proceed to the next phase until every item in the current phase's Verification Gate has been checked and passes.
- After completing a phase's Verification Gate, **stop and report the results to the user** (metrics, what was checked, what passed/failed, what was iterated on) and wait for explicit confirmation before starting the next phase. Do not auto-continue through multiple phases unattended.
- If a Verification Gate check fails (e.g. suspiciously high/low accuracy, a nonsensical SHAP direction, a calibration error too large), do not report it as-is and move on — diagnose the likely cause, attempt a fix, re-check, and document the iteration (including failed attempts) in the relevant `README.md`. Only move on once the gate genuinely passes or a clearly-documented reason exists for why it can't (e.g. hardware calibration requires the user to physically take a reading).
- Save every model, metric, and plot to the exact folder paths specified in `BUILD_PLAN.md` §0 — nothing should exist only in a terminal output or chat response.
- For anything requiring a physical action (ESP32 calibration readings, relay switching confirmation, wiring) — stop and ask the user to perform it and report back the reading/result. Do not fabricate or assume a plausible-looking value.
- Two datasets will be provided: `main_data.csv` (UCI household load data) and `kaliakair_openmeteo_solar_raw.csv` (Open-Meteo solar data for Kaliakair, BD). Do not substitute or fetch different data without asking first.
