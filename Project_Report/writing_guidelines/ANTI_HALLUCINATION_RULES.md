# Anti-Hallucination & Provenance Guardrails

> **Precedence Notice:** This document is governed by `SOLAR_HEMS_ACADEMIC_WRITING_MASTER.md`. If any conflict exists, the master writing skill takes absolute precedence.

---

## 1. Zero-Tolerance Guardrails

1. **No Inferred Authorship or Venues:** Never guess journal names, publication years, or author lists. Every citation must match the verified entry in `Project_Report/references/literature.bib`.
2. **No Fabricated Numerical Results:** Never state an accuracy, R², MAE, coverage percentage, or energy-saving figure for an external paper or our project unless verified directly from evaluated data.
3. **No Phantom Limitations:** Never invent limitations to make our work look superior. If an author did not state a limitation, frame the challenge strictly as our comparative analytical gap.
4. **No Reverse Architecture Leaks:** Never assign our project's modules, sensor chips, or protocols (e.g. FastAPI, ESP32 FreeRTOS, ACS712) to external literature unless independently evaluated by that paper.
5. **Missing Information Discipline:** If a quantitative value or implementation detail is missing, insert `[information required: ...]` and continue with available evidence. Do not guess upward.

---

## 2. 4-Point Verification Checklist

Before any statement about a paper is written into report text, it must pass the following check:

```
[ ] 1. Is the publication canonical DOI active and cataloged?
[ ] 2. Did the authors explicitly evaluate the named algorithm/hardware in the cited work?
[ ] 3. Is the stated limitation source-grounded (author-stated) or project-analytical?
[ ] 4. Is the paper classified with its accurate verification level (Tier 1 vs Tier 2)?
```
