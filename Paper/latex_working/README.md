# LaTeX Manuscript Package (Ready for Overleaf)

This directory contains the self-contained IEEE Transactions LaTeX manuscript source code and all referenced assets for:
**"Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework"**

---

##  How to Upload to Overleaf

1. **Upload via Zip**:
   - In Overleaf, click **"New Project"** -> **"Upload Project"**.
   - Select the `Solar_Aware_HEMS_IEEE_IoTJ_Manuscript.zip` file.

2. **Compiler Settings in Overleaf**:
   - **Compiler**: `pdfLaTeX` (Default)
   - **TeX Live version**: `2023` or `2024` (or latest)
   - **Main document**: `main.tex`

3. **Compile**:
   - Click the green **"Recompile"** button. The document compiles cleanly into the full 16-page IEEE IoT Journal manuscript.

---

## 📁 Folder Structure

```
├── main.pdf                  # Pre-compiled 16-page IEEE IoTJ journal manuscript
├── main.tex                  # Main LaTeX source file (entrypoint)
├── references.bib            # BibTeX bibliography (54 verified references)
├── IEEEtran.cls              # IEEE Transactions LaTeX class file
├── IEEEtran.bst              # IEEE Transactions BibTeX style file
├── Makefile                  # Local compilation script (make clean && make)
├── README.md                 # This documentation guide
├── sections/                 # Modular manuscript sections
│   ├── 01_introduction.tex
│   ├── 02_related_work.tex
│   ├── 04_system_architecture.tex
│   ├── 05_forecasting_models.tex
│   ├── 06_uncertainty_risk.tex
│   ├── 07_explainable_ai.tex
│   ├── 08_hardware_implementation.tex
│   ├── 09_results_discussion.tex
│   ├── 10_limitations.tex
│   └── 11_conclusion.tex
└── figures/                  # All self-contained high-resolution figures
    ├── diagrams/
    ├── hardware/
    ├── risk_uncertainty/
    ├── ui_screenshots/
    ├── xai/
    └── fig_forecast_trajectories.png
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
