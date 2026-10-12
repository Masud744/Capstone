# Visual Assets and Figures Provenance Guide

This directory catalogs the authentic visual artifacts produced across the Solar-Aware HEMS repository. To maintain storage efficiency and prevent redundant binary bloat, image and plot files are indexed to their authoritative repository source locations.

---

## 1. Visual Asset Categories & Source Directories

| Category | Primary Directory | Asset Count | Description |
|---|---|---|---|
| **System & UI Screenshots** | [`Screenshoots/`](file:///home/shahriar-alom-masud/Capstone/capstone/Screenshoots/) | 20 images | Live frontend dashboard screenshots (Overview, Forecast, Appliances, Energy Accounting, Insights, XAI, History, Admin, Auth, Chatbot). |
| **Hardware & Prototype Photos** | [`Screenshoots/`](file:///home/shahriar-alom-masud/Capstone/capstone/Screenshoots/) | 5 images | High-resolution physical prototype photography (enclosure, dual-bank relays, ESP32, current/voltage sensors, bench wiring, SmartProv setup). |
| **Schematics & Diagrams** | [`Screenshoots/`](file:///home/shahriar-alom-masud/Capstone/capstone/Screenshoots/), [`firmware/wiring_diagrams/`](file:///home/shahriar-alom-masud/Capstone/capstone/firmware/wiring_diagrams/) | 2 files | Complete hardware circuit schematics (SVG vector and PNG render) showing ESP32 pinouts, optocoupled relay banks, voltage divider, and AC sensor interfaces. |
| **Solar ML Plots** | [`ml/solar/results/plots/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/solar/results/plots/) | 38 plots | Time series fits, residual histograms, actual-vs-predicted scatter plots, feature importances, and exploratory data analysis distributions for solar forecasting. |
| **Load ML Plots** | [`ml/load/results/plots/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/load/results/plots/) | 33 plots | Time series predictions, residual analyses, scatter plots, feature importances, and EDA boxplots across 5 ML models + leaky baseline for household load forecasting. |
| **Risk & Uncertainty Plots** | [`ml/risk_module/coverage_experiments/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/risk_module/coverage_experiments/) | 11 plots | Empirical coverage curves, $k$-sensitivity tradeoffs, safety-utilization curves, bucketed vs. global $\sigma$ distributions, and synthetic decision matrix evaluations. |
| **Explainable AI (XAI) Plots** | [`ml/xai/shap_outputs/`](file:///home/shahriar-alom-masud/Capstone/capstone/ml/xai/shap_outputs/) | 14 plots | Global SHAP summary bar plots, beeswarm distributions, single-sample force plots, waterfall attribution plots, and feature dependence plots for solar and load models. |

---

## 2. Authoritative Index Reference
For a complete asset-by-asset itemization with suitability assessments for the academic report, see:
[`Project_Report/audit/VISUAL_ASSET_INVENTORY.md`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/audit/VISUAL_ASSET_INVENTORY.md)
