# Visual Asset Mapping and Report Usage Guide

This document maps all visual assets physically copied into the [`Project_Report/figures/`](file:///home/shahriar-alom-masud/Capstone/capstone/Project_Report/figures/) workspace back to their original repository sources, detailing their empirical evidence category, what each visual demonstrates, and their target section/chapter usage in the final report.

> **Evidence Grounding Notice:** All images, plots, and schematics indexed below represent authentic experimental or photographic artifacts generated directly from repository code, ML training pipelines, or bench measurements.

---

## 1. Machine Learning Visual Evidence (`Project_Report/figures/ml/`)

### A. Model Comparisons (`figures/ml/model_comparisons/`)
| Copied Path | Original Repository Path | Evidence Category | What It Demonstrates | Target Report Chapter / Section |
|---|---|---|---|---|
| `figures/ml/model_comparisons/solar_model_comparison_bar.png` | `ml/solar/results/plots/model_comparison_bar.png` | ML Performance | Comparative bar chart of MAE, RMSE, and $R^2$ across 5 candidate solar forecasting models | Chapter 4: Solar Generation Forecasting Benchmark |
| `figures/ml/model_comparisons/load_model_comparison_bar.png` | `ml/load/results/plots/model_comparison_bar.png` | ML Performance | Comparative bar chart of MAE, RMSE, and $R^2$ across 5 candidate household load forecasting models | Chapter 4: Household Load Forecasting Benchmark |

### B. Solar Forecasting Models & EDA (`figures/ml/solar/`)
| Copied Path | Original Repository Path | Evidence Category | What It Demonstrates | Target Report Chapter / Section |
|---|---|---|---|---|
| `figures/ml/solar/eda_correlation_heatmap.png` | `ml/solar/results/plots/eda_correlation_heatmap.png` | Dataset EDA | Correlation matrix across solar radiation variables, cloud cover, humidity, and temperature | Chapter 3: Dataset Characterization & Preprocessing |
| `figures/ml/solar/eda_hourly_boxplot.png` | `ml/solar/results/plots/eda_hourly_boxplot.png` | Dataset EDA | Diurnal distribution of solar irradiance across 24 hours in Kaliakair, Bangladesh | Chapter 3: Dataset Characterization & Preprocessing |
| `figures/ml/solar/eda_monthly_boxplot.png` | `ml/solar/results/plots/eda_monthly_boxplot.png` | Dataset EDA | Seasonal solar generation variations (monsoon cloud cover vs. winter clear sky) | Chapter 3: Dataset Characterization & Preprocessing |
| `figures/ml/solar/eda_target_distribution.png` | `ml/solar/results/plots/eda_target_distribution.png` | Dataset EDA | Target solar generation distribution ($P_{\text{solar}}$) showing nighttime zero inflation | Chapter 3: Dataset Characterization & Preprocessing |
| `figures/ml/solar/eda_timeseries_full.png` | `ml/solar/results/plots/eda_timeseries_full.png` | Dataset EDA | Continuous 2020–2026 multi-year hourly solar irradiance timeseries | Chapter 3: Dataset Characterization & Preprocessing |
| `figures/ml/solar/random_forest_timeseries.png` | `ml/solar/results/plots/random_forest_timeseries.png` | ML Performance | Test-set timeseries overlay of actual vs. predicted solar power for Random Forest ($R^2=0.9547$) | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/solar/random_forest_scatter.png` | `ml/solar/results/plots/random_forest_scatter.png` | ML Performance | Actual vs. Predicted scatter plot showing tight diagonal alignment | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/solar/random_forest_residuals.png` | `ml/solar/results/plots/random_forest_residuals.png` | ML Diagnostics | Residual error vs. predicted value scatter plot for Random Forest | Chapter 4: Residual & Error Analysis |
| `figures/ml/solar/random_forest_residual_hist.png` | `ml/solar/results/plots/random_forest_residual_hist.png` | ML Diagnostics | Solar residual error histogram informing the global standard deviation $\sigma_{\text{solar}} = 0.1225\text{ kW}$ | Chapter 4: Uncertainty Quantification Modeling |
| `figures/ml/solar/random_forest_feature_importance.png` | `ml/solar/results/plots/random_forest_feature_importance.png` | Feature Importance | Gini feature importance ranking showing `shortwave_radiation` as dominant predictor | Chapter 4: Feature Importance Analysis |
| `figures/ml/solar/xgboost_timeseries.png` | `ml/solar/results/plots/xgboost_timeseries.png` | ML Performance | Test-set timeseries overlay for XGBoost solar model ($R^2=0.9532$) | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/solar/xgboost_scatter.png` | `ml/solar/results/plots/xgboost_scatter.png` | ML Performance | Actual vs. predicted scatter plot for XGBoost solar model | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/solar/xgboost_residuals.png` | `ml/solar/results/plots/xgboost_residuals.png` | ML Diagnostics | Residual scatter plot for XGBoost solar model | Chapter 4: Residual & Error Analysis |
| `figures/ml/solar/xgboost_residual_hist.png` | `ml/solar/results/plots/xgboost_residual_hist.png` | ML Diagnostics | Residual histogram for XGBoost solar model | Chapter 4: Residual & Error Analysis |
| `figures/ml/solar/xgboost_feature_importance.png` | `ml/solar/results/plots/xgboost_feature_importance.png` | Feature Importance | Gini feature importance for XGBoost solar model | Chapter 4: Feature Importance Analysis |
| `figures/ml/solar/svr_timeseries.png` | `ml/solar/results/plots/svr_timeseries.png` | ML Performance | Test-set timeseries overlay for SVR solar model ($R^2=0.9327$) | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/solar/svr_scatter.png` | `ml/solar/results/plots/svr_scatter.png` | ML Performance | Actual vs. predicted scatter plot for SVR solar model | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/solar/svr_residuals.png` | `ml/solar/results/plots/svr_residuals.png` | ML Diagnostics | Residual scatter plot for SVR solar model | Chapter 4: Residual & Error Analysis |
| `figures/ml/solar/svr_residual_hist.png` | `ml/solar/results/plots/svr_residual_hist.png` | ML Diagnostics | Residual histogram for SVR solar model | Chapter 4: Residual & Error Analysis |
| `figures/ml/solar/decision_tree_timeseries.png` | `ml/solar/results/plots/decision_tree_timeseries.png` | ML Performance | Test-set timeseries overlay for Decision Tree solar model ($R^2=0.9486$) | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/solar/decision_tree_scatter.png` | `ml/solar/results/plots/decision_tree_scatter.png` | ML Performance | Actual vs. predicted scatter plot for Decision Tree solar model | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/solar/decision_tree_residuals.png` | `ml/solar/results/plots/decision_tree_residuals.png` | ML Diagnostics | Residual scatter plot for Decision Tree solar model | Chapter 4: Residual & Error Analysis |
| `figures/ml/solar/decision_tree_residual_hist.png` | `ml/solar/results/plots/decision_tree_residual_hist.png` | ML Diagnostics | Residual histogram for Decision Tree solar model | Chapter 4: Residual & Error Analysis |
| `figures/ml/solar/decision_tree_feature_importance.png` | `ml/solar/results/plots/decision_tree_feature_importance.png` | Feature Importance | Feature importance ranking for Decision Tree solar model | Chapter 4: Feature Importance Analysis |
| `figures/ml/solar/linear_regression_timeseries.png` | `ml/solar/results/plots/linear_regression_timeseries.png` | ML Performance | Test-set timeseries overlay for Linear Regression solar model ($R^2=0.5690$) | Chapter 4: Baseline Models |
| `figures/ml/solar/linear_regression_scatter.png` | `ml/solar/results/plots/linear_regression_scatter.png` | ML Performance | Actual vs. predicted scatter plot for Linear Regression | Chapter 4: Baseline Models |
| `figures/ml/solar/linear_regression_residuals.png` | `ml/solar/results/plots/linear_regression_residuals.png` | ML Diagnostics | Residual scatter showing severe non-linear heteroscedasticity | Chapter 4: Baseline Models |
| `figures/ml/solar/linear_regression_residual_hist.png` | `ml/solar/results/plots/linear_regression_residual_hist.png` | ML Diagnostics | Residual histogram for Linear Regression | Chapter 4: Baseline Models |
| `figures/ml/solar/rf_leaky_baseline_timeseries.png` | `ml/solar/results/plots/rf_leaky_baseline_timeseries.png` | Leakage Audit | Leaky baseline timeseries showing artificial 1:1 trace ($R^2=1.000$) | Chapter 4: Target Leakage Remediation |
| `figures/ml/solar/rf_leaky_baseline_scatter.png` | `ml/solar/results/plots/rf_leaky_baseline_scatter.png` | Leakage Audit | Leaky baseline scatter plot collapsing into exact diagonal line | Chapter 4: Target Leakage Remediation |
| `figures/ml/solar/rf_leaky_baseline_residuals.png` | `ml/solar/results/plots/rf_leaky_baseline_residuals.png` | Leakage Audit | Residual scatter showing near-zero ($10^{-4}$) noise on leaky data | Chapter 4: Target Leakage Remediation |
| `figures/ml/solar/rf_leaky_baseline_residual_hist.png` | `ml/solar/results/plots/rf_leaky_baseline_residual_hist.png` | Leakage Audit | Leaky residual histogram collapsed entirely at 0 | Chapter 4: Target Leakage Remediation |
| `figures/ml/solar/rf_leaky_baseline_feature_importance.png` | `ml/solar/results/plots/rf_leaky_baseline_feature_importance.png` | Leakage Audit | Feature importance showing 99.8% weight concentrated on leaked GTI feature | Chapter 4: Target Leakage Remediation |
| `figures/ml/solar/physical_formula_timeseries.png` | `ml/solar/results/plots/physical_formula_timeseries.png` | Model Benchmark | Timeseries overlay of analytical photovoltaic physics model | Chapter 4: Analytical Physics vs. ML |
| `figures/ml/solar/physical_formula_scatter.png` | `ml/solar/results/plots/physical_formula_scatter.png` | Model Benchmark | Scatter plot for physical formula output | Chapter 4: Analytical Physics vs. ML |
| `figures/ml/solar/physical_formula_residuals.png` | `ml/solar/results/plots/physical_formula_residuals.png` | Model Benchmark | Residual plot for physical photovoltaic formula | Chapter 4: Analytical Physics vs. ML |
| `figures/ml/solar/physical_formula_residual_hist.png` | `ml/solar/results/plots/physical_formula_residual_hist.png` | Model Benchmark | Residual histogram for physical formula | Chapter 4: Analytical Physics vs. ML |

### C. Household Load Forecasting Models & EDA (`figures/ml/load/`)
| Copied Path | Original Repository Path | Evidence Category | What It Demonstrates | Target Report Chapter / Section |
|---|---|---|---|---|
| `figures/ml/load/eda_correlation_heatmap.png` | `ml/load/results/plots/eda_correlation_heatmap.png` | Dataset EDA | Correlation matrix between active power, historical lags, rolling statistics, and weather | Chapter 3: Dataset Characterization & Preprocessing |
| `figures/ml/load/eda_hourly_boxplot.png` | `ml/load/results/plots/eda_hourly_boxplot.png` | Dataset EDA | Hourly load boxplots highlighting morning (07:00–09:00) and evening (18:00–21:00) peaks | Chapter 3: Dataset Characterization & Preprocessing |
| `figures/ml/load/eda_monthly_boxplot.png` | `ml/load/results/plots/eda_monthly_boxplot.png` | Dataset EDA | Monthly load boxplots showing elevated winter demand due to electric heating | Chapter 3: Dataset Characterization & Preprocessing |
| `figures/ml/load/eda_dayofweek_boxplot.png` | `ml/load/results/plots/eda_dayofweek_boxplot.png` | Dataset EDA | Load consumption patterns comparing weekdays vs. weekends | Chapter 3: Dataset Characterization & Preprocessing |
| `figures/ml/load/eda_target_distribution.png` | `ml/load/results/plots/eda_target_distribution.png` | Dataset EDA | Distribution of household active power showing heavy right skew | Chapter 3: Dataset Characterization & Preprocessing |
| `figures/ml/load/eda_timeseries_full.png` | `ml/load/results/plots/eda_timeseries_full.png` | Dataset EDA | 4-year continuous hourly load timeseries (2006–2010) | Chapter 3: Dataset Characterization & Preprocessing |
| `figures/ml/load/random_forest_timeseries.png` | `ml/load/results/plots/random_forest_timeseries.png` | ML Performance | Test-set timeseries overlay of actual vs. predicted load for Random Forest ($R^2=0.5929$) | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/load/random_forest_scatter.png` | `ml/load/results/plots/random_forest_scatter.png` | ML Performance | Actual vs. predicted scatter plot for Random Forest load model | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/load/random_forest_residuals.png` | `ml/load/results/plots/random_forest_residuals.png` | ML Diagnostics | Residual scatter plot for Random Forest load model | Chapter 4: Residual & Error Analysis |
| `figures/ml/load/random_forest_residual_hist.png` | `ml/load/results/plots/random_forest_residual_hist.png` | ML Diagnostics | Residual histogram informing global load standard deviation $\sigma_{\text{load}} = 0.4831\text{ kW}$ | Chapter 4: Uncertainty Quantification Modeling |
| `figures/ml/load/random_forest_feature_importance.png` | `ml/load/results/plots/random_forest_feature_importance.png` | Feature Importance | Gini importance showing $P_{\text{lag\_1}}$ and $P_{\text{rolling\_mean\_24}}$ as primary drivers | Chapter 4: Feature Importance Analysis |
| `figures/ml/load/xgboost_timeseries.png` | `ml/load/results/plots/xgboost_timeseries.png` | ML Performance | Test-set timeseries overlay for XGBoost load model ($R^2=0.5792$) | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/load/xgboost_scatter.png` | `ml/load/results/plots/xgboost_scatter.png` | ML Performance | Actual vs. predicted scatter plot for XGBoost load model | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/load/xgboost_residuals.png` | `ml/load/results/plots/xgboost_residuals.png` | ML Diagnostics | Residual scatter plot for XGBoost load model | Chapter 4: Residual & Error Analysis |
| `figures/ml/load/xgboost_residual_hist.png` | `ml/load/results/plots/xgboost_residual_hist.png` | ML Diagnostics | Residual histogram for XGBoost load model | Chapter 4: Residual & Error Analysis |
| `figures/ml/load/xgboost_feature_importance.png` | `ml/load/results/plots/xgboost_feature_importance.png` | Feature Importance | Feature importance for XGBoost load model | Chapter 4: Feature Importance Analysis |
| `figures/ml/load/svr_timeseries.png` | `ml/load/results/plots/svr_timeseries.png` | ML Performance | Test-set timeseries overlay for SVR load model ($R^2=0.5447$) | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/load/svr_scatter.png` | `ml/load/results/plots/svr_scatter.png` | ML Performance | Actual vs. predicted scatter plot for SVR load model | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/load/svr_residuals.png` | `ml/load/results/plots/svr_residuals.png` | ML Diagnostics | Residual scatter plot for SVR load model | Chapter 4: Residual & Error Analysis |
| `figures/ml/load/svr_residual_hist.png` | `ml/load/results/plots/svr_residual_hist.png` | ML Diagnostics | Residual histogram for SVR load model | Chapter 4: Residual & Error Analysis |
| `figures/ml/load/decision_tree_timeseries.png` | `ml/load/results/plots/decision_tree_timeseries.png` | ML Performance | Test-set timeseries overlay for Decision Tree load model ($R^2=0.4837$) | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/load/decision_tree_scatter.png` | `ml/load/results/plots/decision_tree_scatter.png` | ML Performance | Actual vs. predicted scatter plot for Decision Tree load model | Chapter 4: Machine Learning Benchmark Evaluation |
| `figures/ml/load/decision_tree_residuals.png` | `ml/load/results/plots/decision_tree_residuals.png` | ML Diagnostics | Residual scatter plot for Decision Tree load model | Chapter 4: Residual & Error Analysis |
| `figures/ml/load/decision_tree_residual_hist.png` | `ml/load/results/plots/decision_tree_residual_hist.png` | ML Diagnostics | Residual histogram for Decision Tree load model | Chapter 4: Residual & Error Analysis |
| `figures/ml/load/decision_tree_feature_importance.png` | `ml/load/results/plots/decision_tree_feature_importance.png` | Feature Importance | Feature importance ranking for Decision Tree load model | Chapter 4: Feature Importance Analysis |
| `figures/ml/load/linear_regression_timeseries.png` | `ml/load/results/plots/linear_regression_timeseries.png` | ML Performance | Test-set timeseries overlay for Linear Regression load model ($R^2=0.5313$) | Chapter 4: Baseline Models |
| `figures/ml/load/linear_regression_scatter.png` | `ml/load/results/plots/linear_regression_scatter.png` | ML Performance | Actual vs. predicted scatter plot for Linear Regression | Chapter 4: Baseline Models |
| `figures/ml/load/linear_regression_residuals.png` | `ml/load/results/plots/linear_regression_residuals.png` | ML Diagnostics | Residual scatter plot for Linear Regression | Chapter 4: Baseline Models |
| `figures/ml/load/linear_regression_residual_hist.png` | `ml/load/results/plots/linear_regression_residual_hist.png` | ML Diagnostics | Residual histogram for Linear Regression | Chapter 4: Baseline Models |
| `figures/ml/load/rf_leaky_baseline_timeseries.png` | `ml/load/results/plots/rf_leaky_baseline_timeseries.png` | Leakage Audit | Leaky baseline timeseries showing artificial near-perfect trace ($R^2=0.9993$) | Chapter 4: Target Leakage Remediation |
| `figures/ml/load/rf_leaky_baseline_scatter.png` | `ml/load/results/plots/rf_leaky_baseline_scatter.png` | Leakage Audit | Leaky baseline scatter plot collapsing into exact diagonal line | Chapter 4: Target Leakage Remediation |
| `figures/ml/load/rf_leaky_baseline_residuals.png` | `ml/load/results/plots/rf_leaky_baseline_residuals.png` | Leakage Audit | Residual scatter showing near-zero error on leaked current intensity data | Chapter 4: Target Leakage Remediation |
| `figures/ml/load/rf_leaky_baseline_residual_hist.png` | `ml/load/results/plots/rf_leaky_baseline_residual_hist.png` | Leakage Audit | Leaky residual histogram collapsed entirely around 0 | Chapter 4: Target Leakage Remediation |
| `figures/ml/load/rf_leaky_baseline_feature_importance.png` | `ml/load/results/plots/rf_leaky_baseline_feature_importance.png` | Leakage Audit | Feature importance showing 99.9% weight on leaked same-hour current intensity | Chapter 4: Target Leakage Remediation |

---

## 2. Risk & Uncertainty Quantification Visual Evidence (`Project_Report/figures/risk_uncertainty/`)

| Copied Path | Original Repository Path | Evidence Category | What It Demonstrates | Target Report Chapter / Section |
|---|---|---|---|---|
| `figures/risk_uncertainty/k_sensitivity_combined.png` | `ml/risk_module/coverage_experiments/k_sensitivity_combined.png` | Uncertainty & Risk | Combined empirical coverage and solar utilization curves across $k \in [0.5, 2.5]$ | Chapter 4: Uncertainty & Risk-Aware Decision Engine |
| `figures/risk_uncertainty/k_sensitivity_solar.png` | `ml/risk_module/coverage_experiments/k_sensitivity_solar.png` | Uncertainty & Risk | Solar coverage probability vs. solar utilization rate justifying $k=1.0$ operating point | Chapter 4: Uncertainty & Risk-Aware Decision Engine |
| `figures/risk_uncertainty/k_sensitivity_load.png` | `ml/risk_module/coverage_experiments/k_sensitivity_load.png` | Uncertainty & Risk | Load over-prediction coverage probability curve across safety multipliers $k$ | Chapter 4: Uncertainty & Risk-Aware Decision Engine |
| `figures/risk_uncertainty/bucketed_sigma.png` | `ml/risk_module/coverage_experiments/bucketed_sigma.png` | Uncertainty & Risk | Stratified residual $\sigma$ values across cloud-cover bins and hour-of-day blocks | Chapter 4: Heteroscedastic Uncertainty Modeling |
| `figures/risk_uncertainty/global_vs_bucketed_comparison.png` | `ml/risk_module/coverage_experiments/global_vs_bucketed_comparison.png` | Uncertainty & Risk | Direct empirical coverage comparison between constant global $\sigma$ and dynamic bucketed $\sigma$ | Chapter 4: Heteroscedastic Uncertainty Modeling |
| `figures/risk_uncertainty/residual_distributions.png` | `ml/risk_module/coverage_experiments/residual_distributions.png` | Uncertainty & Risk | Empirical error distribution overlays showing non-Gaussian heavy tails | Chapter 4: Empirical vs. Gaussian Formulations |
| `figures/risk_uncertainty/safe_solar_clipping.png` | `ml/risk_module/coverage_experiments/safe_solar_clipping.png` | Uncertainty & Risk | Non-negative lower-bound clipping effect ($\max(0, \hat{P}_{\text{solar}} - k\sigma)$) preventing negative solar estimates | Chapter 4: Decision Engine Mathematical Formulation |
| `figures/risk_uncertainty/decision_evaluation.png` | `ml/risk_module/coverage_experiments/decision_evaluation.png` | Risk Evaluation | Decision matrix breakdown (Correct-ALLOW, Correct-DENY, Incorrect-ALLOW, Incorrect-DENY) | Chapter 4: Risk Matrix Evaluation |
| `figures/risk_uncertainty/decision_evaluation_global.png` | `ml/risk_module/coverage_experiments/decision_evaluation_global.png` | Risk Evaluation | Decision matrix breakdown under constant global $\sigma$ formulation | Chapter 4: Risk Matrix Evaluation |
| `figures/risk_uncertainty/decision_evaluation_bucketed.png` | `ml/risk_module/coverage_experiments/decision_evaluation_bucketed.png` | Risk Evaluation | Decision matrix breakdown under dynamic bucketed $\sigma$ formulation | Chapter 4: Risk Matrix Evaluation |
| `figures/risk_uncertainty/decision_evaluation_device_sensitivity.png` | `ml/risk_module/coverage_experiments/decision_evaluation_device_sensitivity.png` | Risk Evaluation | Decision outcome sensitivity across appliance power ratings ($0.5\text{ kW}$ vs. $1.2\text{ kW}$) demonstrating synthetic conservatism | Chapter 4: Synthetic Pairing Limitations & Evaluation |

---

## 3. Explainable AI (SHAP) Visual Evidence (`Project_Report/figures/xai/`)

| Copied Path | Original Repository Path | Evidence Category | What It Demonstrates | Target Report Chapter / Section |
|---|---|---|---|---|
| `figures/xai/solar_summary_bar.png` | `ml/xai/shap_outputs/solar_summary_bar.png` | Global XAI | Global mean absolute SHAP value bar chart for solar forecasting model | Chapter 4: Explainable AI & Feature Attribution |
| `figures/xai/solar_beeswarm.png` | `ml/xai/shap_outputs/solar_beeswarm.png` | Global XAI | Beeswarm summary plot displaying impact and directionality of solar predictors | Chapter 4: Explainable AI & Feature Attribution |
| `figures/xai/solar_waterfall_high.png` | `ml/xai/shap_outputs/solar_waterfall_high.png` | Local XAI | Local SHAP waterfall plot explaining a high-generation solar prediction | Chapter 4: Explainable AI & Feature Attribution |
| `figures/xai/solar_waterfall_low.png` | `ml/xai/shap_outputs/solar_waterfall_low.png` | Local XAI | Local SHAP waterfall plot explaining cloud suppression in a low-generation period | Chapter 4: Explainable AI & Feature Attribution |
| `figures/xai/solar_force_high.png` | `ml/xai/shap_outputs/solar_force_high.png` | Local XAI | SHAP force plot showing positive/negative feature pushes for high solar generation | Chapter 4: Explainable AI & Feature Attribution |
| `figures/xai/solar_force_low.png` | `ml/xai/shap_outputs/solar_force_low.png` | Local XAI | SHAP force plot showing feature forces for low solar generation | Chapter 4: Explainable AI & Feature Attribution |
| `figures/xai/solar_dependence_hour.png` | `ml/xai/shap_outputs/solar_dependence_hour.png` | Feature Interaction | SHAP partial dependence plot of solar generation on hour of day | Chapter 4: Feature Interaction Analysis |
| `figures/xai/load_summary_bar.png` | `ml/xai/shap_outputs/load_summary_bar.png` | Global XAI | Global mean absolute SHAP value bar chart for household load forecasting model | Chapter 4: Explainable AI & Feature Attribution |
| `figures/xai/load_beeswarm.png` | `ml/xai/shap_outputs/load_beeswarm.png` | Global XAI | Beeswarm summary plot displaying impact of historical load lags on predictions | Chapter 4: Explainable AI & Feature Attribution |
| `figures/xai/load_waterfall_high.png` | `ml/xai/shap_outputs/load_waterfall_high.png` | Local XAI | Local SHAP waterfall plot explaining peak evening consumption attribution | Chapter 4: Explainable AI & Feature Attribution |
| `figures/xai/load_waterfall_low.png` | `ml/xai/shap_outputs/load_waterfall_low.png` | Local XAI | Local SHAP waterfall plot explaining low baseline load consumption attribution | Chapter 4: Explainable AI & Feature Attribution |
| `figures/xai/load_force_high.png` | `ml/xai/shap_outputs/load_force_high.png` | Local XAI | SHAP force plot for high household load prediction | Chapter 4: Explainable AI & Feature Attribution |
| `figures/xai/load_force_low.png` | `ml/xai/shap_outputs/load_force_low.png` | Local XAI | SHAP force plot for low household load prediction | Chapter 4: Explainable AI & Feature Attribution |
| `figures/xai/load_dependence_power_lag_1.png` | `ml/xai/shap_outputs/load_dependence_power_lag_1.png` | Feature Interaction | SHAP partial dependence plot of predicted load on 1-hour lag power ($P_{\text{lag\_1}}$) | Chapter 4: Feature Interaction Analysis |

---

## 4. Hardware Photography & Schematics (`Project_Report/figures/hardware/`)

| Copied Path | Original Repository Path | Evidence Category | What It Demonstrates | Target Report Chapter / Section |
|---|---|---|---|---|
| `figures/hardware/prototype_view_1.jpeg` | `Screenshoots/prototype_view_1.jpeg` | Hardware Photo | Full frontal view of the assembled physical prototype enclosure, toggle switches, and terminal blocks | Chapter 3 / 5: Hardware Prototype Implementation |
| `figures/hardware/prototype_view_2.jpeg` | `Screenshoots/prototype_view_2.jpeg` | Hardware Photo | Top-down internal layout showing ESP32 NodeMCU, optocoupled 8-channel relay module, and DC distribution | Chapter 3 / 5: Hardware Prototype Implementation |
| `figures/hardware/prototype_view_3.jpeg` | `Screenshoots/prototype_view_3.jpeg` | Hardware Photo | Close-up view of ACS712 current sensor, ZMPT101B voltage transformer, and AC line isolation | Chapter 3 / 5: Hardware Prototype Implementation |
| `figures/hardware/prototype_view_4.jpeg` | `Screenshoots/prototype_view_4.jpeg` | Hardware Photo | Bench testing setup with connected Walton WTF9M3 fan load and digital multimeter | Chapter 3 / 5: Hardware Calibration & Bench Validation |
| `figures/hardware/SmartProv.jpeg` | `Screenshoots/SmartProv.jpeg` | Provisioning Photo | Mobile captive portal interface during dynamic SmartProv Wi-Fi network configuration | Chapter 3 / 5: Embedded Firmware & Network Provisioning |
| `figures/hardware/circuit_image.svg` | `firmware/wiring_diagrams/circuit_image.svg` | Hardware Schematic | Complete publication-ready vector schematic of ESP32 GPIO pinout, dual relay banks, and sensor interfaces | Chapter 3 / 5: Circuit Schematic & Hardware Architecture |
| `figures/hardware/circuit_image.png` | `Screenshoots/circuit_image.png` | Hardware Schematic | High-resolution raster render of the complete hardware circuit schematic | Chapter 3 / 5: Circuit Schematic & Hardware Architecture |

---

## 5. System Architecture & Database Renders (`Project_Report/figures/system_architecture/`)

| Copied Path | Original Repository Path | Evidence Category | What It Demonstrates | Target Report Chapter / Section |
|---|---|---|---|---|
| `figures/system_architecture/circuit_image.svg` | `firmware/wiring_diagrams/circuit_image.svg` | System Architecture | Vector schematic of dual-source AC power routing and optocoupled relay interlock | Chapter 3 / 4: System Architecture & Dataflow |
| `figures/system_architecture/circuit_image.png` | `Screenshoots/circuit_image.png` | System Architecture | High-resolution raster schematic of full system interconnects | Chapter 3 / 4: System Architecture & Dataflow |
| `figures/system_architecture/database_ss.png` | `Screenshoots/database_ss.png` | Database Schema | PostgreSQL/Supabase database tables, schema relations, and telemetry logs | Chapter 3 / 4: Database Design & Backend Architecture |

---

## 6. Live Dashboard & User Interface Screenshots (`Project_Report/figures/ui_screenshots/`)

| Copied Path | Original Repository Path | Evidence Category | What It Demonstrates | Target Report Chapter / Section |
|---|---|---|---|---|
| `figures/ui_screenshots/overview_1.png` | `Screenshoots/overview_1.png` | Dashboard UI | Top hero card displaying live solar power, weather context, generation metrics, and power flow | Chapter 4 / 5: User Interface & Human-in-the-Loop Decision Support |
| `figures/ui_screenshots/overview_2.png` | `Screenshoots/overview_2.png` | Dashboard UI | Sensor telemetry grid with live True-RMS AC voltage ($228.16\text{ V}$), current, power, and Data Honesty Badges | Chapter 4 / 5: User Interface & Human-in-the-Loop Decision Support |
| `figures/ui_screenshots/overview_3.png` | `Screenshoots/overview_3.png` | Dashboard UI | 4-channel appliance quick-controls and dual-source relay selector statuses | Chapter 4 / 5: User Interface & Human-in-the-Loop Decision Support |
| `figures/ui_screenshots/forcast_1.png` | `Screenshoots/forcast_1.png` | Dashboard UI | 24-hour ahead horizon forecasting chart with confidence intervals and safe solar surplus shaded region | Chapter 4 / 5: User Interface & Human-in-the-Loop Decision Support |
| `figures/ui_screenshots/forcast_2.png` | `Screenshoots/forcast_2.png` | Dashboard UI | Hourly horizon forecast table with model confidence scores and risk indicators | Chapter 4 / 5: User Interface & Human-in-the-Loop Decision Support |
| `figures/ui_screenshots/appliance_1.png` | `Screenshoots/appliance_1.png` | Dashboard UI | Interactive Appliance Safety Checker showing real-time ALLOW/DENY evaluation and risk surplus breakdown | Chapter 4 / 5: User Interface & Human-in-the-Loop Decision Support |
| `figures/ui_screenshots/appliance_2.png` | `Screenshoots/appliance_2.png` | Dashboard UI | 24-hour optimal schedule recommendations for shiftable appliances ranked by surplus solar | Chapter 4 / 5: User Interface & Human-in-the-Loop Decision Support |
| `figures/ui_screenshots/appliance_3.png` | `Screenshoots/appliance_3.png` | Dashboard UI | Appliance catalog management interface showing power ratings and priority tiers | Chapter 4 / 5: User Interface & Human-in-the-Loop Decision Support |
| `figures/ui_screenshots/energy_page.png` | `Screenshoots/energy_page.png` | Dashboard UI | Energy accounting view displaying solar self-consumption, grid displacement, and BDT monetary savings | Chapter 4 / 5: User Interface & Human-in-the-Loop Decision Support |
| `figures/ui_screenshots/history_page.png` | `Screenshoots/history_page.png` | Dashboard UI | Historical telemetry event logs and relay switching audit trail | Chapter 4 / 5: User Interface & Human-in-the-Loop Decision Support |
| `figures/ui_screenshots/xai_1.png` | `Screenshoots/xai_1.png` | Dashboard UI | Explainable AI dashboard showing global SHAP feature importance charts and model summary cards | Chapter 4 / 5: User Interface & Human-in-the-Loop Decision Support |
| `figures/ui_screenshots/xai_2.png` | `Screenshoots/xai_2.png` | Dashboard UI | Local SHAP waterfall breakdown and automated natural-language explanation generation | Chapter 4 / 5: User Interface & Human-in-the-Loop Decision Support |
| `figures/ui_screenshots/solarmate_ai.png` | `Screenshoots/solarmate_ai.png` | Dashboard UI | SolarMate AI Chatbot conversational assistant with 10 deterministic read tools and relay safety separation | Chapter 4 / 5: User Interface & Human-in-the-Loop Decision Support |
| `figures/ui_screenshots/settings.png` | `Screenshoots/settings.png` | Dashboard UI | User configuration dashboard for tariffs, location coordinates, array peak power, and notification bounds | Chapter 4 / 5: System Configuration |
| `figures/ui_screenshots/admin_page.png` | `Screenshoots/admin_page.png` | Dashboard UI | Administrative user approval panel and system health monitor | Chapter 4 / 5: System Security & Administration |
| `figures/ui_screenshots/Login_page.png` | `Screenshoots/Login_page.png` | Dashboard UI | Secure user authentication login screen | Appendix: Authentication System |
| `figures/ui_screenshots/signup_page.png` | `Screenshoots/signup_page.png` | Dashboard UI | User registration interface with password validation | Appendix: Authentication System |
| `figures/ui_screenshots/Forget_pass.png` | `Screenshoots/Forget_pass.png` | Dashboard UI | Password recovery interface | Appendix: Authentication System |
| `figures/ui_screenshots/signup_auth_mail.png` | `Screenshoots/signup_auth_mail.png` | Dashboard UI | Email confirmation notice screen | Appendix: Authentication System |
