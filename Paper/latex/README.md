# LaTeX Manuscript Package (Ready for Overleaf)

This directory contains the self-contained IEEE Transactions LaTeX manuscript source code and all referenced assets for:
**"Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework"**

---

##  How to Upload to Overleaf

1. **Upload via Zip**:
   - Download `latex.zip` from the `Paper/` directory (or zip this `latex/` folder).
   - In Overleaf, click **"New Project"** -> **"Upload Project"**.
   - Select the `latex.zip` file.

2. **Compiler Settings in Overleaf**:
   - **Compiler**: `pdfLaTeX` (Default)
   - **TeX Live version**: `2023` or `2024` (or latest)
   - **Main document**: `main.tex`

3. **Compile**:
   - Click the green **"Recompile"** button. The document will compile cleanly into the full 18-page IEEE journal manuscript.

---

##  Folder Structure

```
latex/
├── main.tex                  # Main LaTeX source file (entrypoint)
├── references.bib            # BibTeX bibliography
├── IEEEtran.cls              # IEEE Transactions LaTeX class file
├── IEEEtran.bst              # IEEE Transactions BibTeX style file
├── Makefile                  # Local compilation script
├── README.md                 # This guide
├── sections/                 # Modular manuscript sections
│   ├── 01_introduction.tex
│   ├── 02_related_work.tex
│   ├── 03_gaps_contributions.tex
│   ├── 04_system_architecture.tex
│   ├── 05_forecasting_models.tex
│   ├── 06_uncertainty_risk.tex
│   ├── 07_explainable_ai.tex
│   ├── 08_hardware_implementation.tex
│   ├── 09_results_discussion.tex
│   ├── 10_limitations.tex
│   └── 11_conclusion.tex
└── figures/                  # All self-contained high-resolution figures
    ├── fig_forecast_trajectories.png
    ├── generated_diagrams/
    ├── hardware/
    ├── risk_uncertainty/
    ├── ui_screenshots/
    └── xai/
```

---

##  Local Compilation

If you have TeX Live installed locally on Linux / macOS:
```bash
make
```
or manually:
```bash
pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```
