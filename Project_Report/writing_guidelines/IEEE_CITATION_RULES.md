# IEEE Citation & Referencing Rules

> **Precedence Notice:** This document is governed by `SOLAR_HEMS_ACADEMIC_WRITING_MASTER.md`. If any conflict exists, the master writing skill takes absolute precedence.

---

## 1. In-Text Citation Syntax & Discipline

1. **Numeric Brackets:** Citations must appear within square brackets aligned with punctuation:
   - Correct: `...as demonstrated by Devanathan et al. [2].`
   - Correct: `...in previous studies [4], [7], [12]–[15].`
   - Incorrect: `...as demonstrated by [Devanathan2025]` or `(Devanathan et al., 2025)`.
2. **Grammatical Integration:**
   - When referencing authors directly: `Nejati Amiri et al. [1] proposed...`
   - When referencing findings: `Deep reinforcement learning has been explored for microgrid management [1], [4], [5].`
   - Do not use citation numbers as nouns unless grammatically fluent (*prefer "In [3], Yuan et al. presented..." over "[3] presented..."*).
3. **Citation Support Discipline:**
   - Citations must specifically support the assertion being made.
   - Do not attach citations merely for decoration.
   - Do not cite a paper for a claim or capability not supported by verified evidence.

---

## 2. Multi-Author Formatting Rules

- **1 Author:** `Brester [18]`
- **2 Authors:** `Verdone and Panella [14]`
- **3 or More Authors:** `Nejati Amiri et al. [1]` (Use *et al.* consistently).

---

## 3. BibTeX & Provenance Requirements

Every entry in `Project_Report/references/literature.bib` must contain accurate bibliographic metadata from verified indexing records:
- `author`: Complete author list formatted as `Last, First and Last, First`
- `title`: Enclosed in double braces `{{Exact Title}}`
- `journal` or `booktitle`: Full official name of publication venue
- `year`: 4-digit publication year
- `publisher`: IEEE, Elsevier, Springer, Nature, etc.
- `doi`: Clean canonical DOI (e.g., `10.1109/access.2025.3601722`)
- `url`: Direct canonical URL (`https://doi.org/...`)
- `note`: Internal provenance and verification tier metadata (Tier 1 vs. Tier 2)
