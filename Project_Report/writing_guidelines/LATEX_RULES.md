# LaTeX Formatting & Typesetting Standards

> **Precedence Notice:** This document is governed by `SOLAR_HEMS_ACADEMIC_WRITING_MASTER.md`. If any conflict exists, the master writing skill takes absolute precedence.

---

## 1. Document Class & Layout Compatibility

- Primary Template: `Project_Report_Writing_format/phdthesis.cls` / `msthesis.cls`
- Encoding: UTF-8 standard.
- Compilation Engine: `pdflatex` / `xelatex` with BibTeX bibliography backend.

---

## 2. Table Design & Standards

1. **Publication Quality (`booktabs` style):**
   - Use `\toprule`, `\midrule`, and `\bottomrule`.
   - Never use vertical rules (`|`) in formal final journal/thesis tables.
2. **Column Alignment & Width Control:**
   - Use explicit paragraph column widths (`p{3.5cm}`) or `tabularx` (`X` columns) for text-heavy synthesis tables to prevent page overflow.
   - Align numeric columns on decimal points or center them cleanly.
3. **Table Numbering & Captions:**
   - Captions must be self-contained, descriptive, and placed above the table environment (`\caption{...}\label{tab:...}`).

---

## 3. Mathematical Notation & Equation Layout

- **Safe Solar Estimation:** $S_{\text{safe}}(t) = \max(0, \hat{S}(t) - k \times \sigma_{\text{solar}}(t))$
- **Conservative Load Estimation:** $L_{\text{safe}}(t) = \hat{L}(t) + k \times \sigma_{\text{load}}(t)$
- **Safe Net Surplus:** $P_{\text{surplus}}(t) = S_{\text{safe}}(t) - L_{\text{safe}}(t)$
- Subscripts: Text labels in roman font ($S_{\text{safe}}$, $\sigma_{\text{load}}$).
- Vectors and Matrices: Boldface ($\mathbf{x}_t$, $\mathbf{W}$).
- Number equations sequentially within chapters (`\begin{equation} ... \end{equation}`).

---

## 4. Figure & Plot Embedding

- Vector graphics preferred (`.pdf`, `.eps`) for diagrams, line charts, and boxplots.
- High-resolution raster (`.png`, minimum 300 DPI) for SHAP summary plots and photographic hardware setups.
- Place all figures in `Project_Report/figures/` and reference via `\includegraphics[width=\linewidth]{figures/...}`.
