import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.size'] = 8.5
plt.rcParams['axes.labelsize'] = 8.5
plt.rcParams['axes.titlesize'] = 9.0
plt.rcParams['xtick.labelsize'] = 8.0
plt.rcParams['ytick.labelsize'] = 8.0
plt.rcParams['legend.fontsize'] = 7.5

df_solar = pd.read_csv("ml/solar/data/solar_test_predictions.csv")
df_solar["time"] = pd.to_datetime(df_solar["time"])
sub_solar = df_solar[(df_solar["time"] >= "2025-05-10") & (df_solar["time"] < "2025-05-13")].copy()

df_load = pd.read_csv("ml/load/data/load_test_predictions.csv")
df_load["DateTime"] = pd.to_datetime(df_load["DateTime"])
sub_load = df_load[(df_load["DateTime"] >= "2010-02-15") & (df_load["DateTime"] < "2010-02-18")].copy()

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.16, 3.2), dpi=300, sharex=False)

# --- Panel (a): Solar PV ---
ax1.plot(sub_solar["time"], sub_solar["solar_power_kW"], label="Actual Generation", color="#08519c", lw=1.6, zorder=3)
ax1.plot(sub_solar["time"], sub_solar["pred_rf"], label=r"Random Forest ($R^2 = 0.9547$)", color="#d94801", lw=1.5, ls="-", zorder=4)
ax1.plot(sub_solar["time"], sub_solar["pred_xgb"], label=r"XGBoost ($R^2 = 0.9532$)", color="#2ca25f", lw=1.2, ls="--", zorder=2)
ax1.fill_between(sub_solar["time"], sub_solar["solar_power_kW"], sub_solar["pred_rf"], color="#d94801", alpha=0.15, label="Prediction Residual")

ax1.set_title("(a) Solar Photovoltaic Generation: 72-Hour Continuous Held-Out Test Trajectory (Kaliakair, BD)", fontweight="bold", pad=4)
ax1.set_ylabel("Power (kW)")
ax1.set_ylim(-0.08, 2.5)
ax1.grid(True, linestyle=":", alpha=0.6)
ax1.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.95, edgecolor="#d0d0d0", ncol=4, borderpad=0.25, handlelength=1.4)
ax1.xaxis.set_major_formatter(mdates.DateFormatter('%b %d, %H:00'))
ax1.xaxis.set_major_locator(mdates.HourLocator(byhour=[0, 12]))

# --- Panel (b): Household Load ---
ax2.plot(sub_load["DateTime"], sub_load["Global_active_power"], label="Actual Demand", color="#08519c", lw=1.6, zorder=3)
ax2.plot(sub_load["DateTime"], sub_load["pred_rf"], label=r"Random Forest ($R^2 = 0.5929$)", color="#d94801", lw=1.5, ls="-", zorder=4)
ax2.plot(sub_load["DateTime"], sub_load["pred_xgb"], label=r"XGBoost ($R^2 = 0.5792$)", color="#2ca25f", lw=1.2, ls="--", zorder=2)
ax2.fill_between(sub_load["DateTime"], sub_load["Global_active_power"], sub_load["pred_rf"], color="#d94801", alpha=0.15, label="Prediction Residual")

ax2.set_title("(b) Residential Electrical Load: 72-Hour Continuous Held-Out Test Trajectory (Sceaux Benchmark)", fontweight="bold", pad=4)
ax2.set_ylabel("Power (kW)")
ax2.set_ylim(-0.15, 6.0)
ax2.grid(True, linestyle=":", alpha=0.6)
ax2.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.95, edgecolor="#d0d0d0", ncol=4, borderpad=0.25, handlelength=1.4)
ax2.xaxis.set_major_formatter(mdates.DateFormatter('%b %d, %H:00'))
ax2.xaxis.set_major_locator(mdates.HourLocator(byhour=[0, 12]))

plt.tight_layout()
output_paths = [
    "Paper/energy_working/figures/fig_forecast_trajectories.png",
    "Paper/energy_working/figures/diagrams/fig_forecast_trajectories.png",
    "Paper/06_Manuscript/figures/fig_forecast_trajectories.png"
]
for p in output_paths:
    plt.savefig(p, dpi=300, bbox_inches="tight")
    print("Saved clean forecast plot to:", p)
