# ==========================================
# INDIAN RIVER WATER QUALITY DASHBOARD
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Output directories
OUTPUT_DIR = PROJECT_DIR / "outputs"
SUMMARY_DIR = OUTPUT_DIR / "summaries"
CHART_DIR = OUTPUT_DIR / "charts"
DASHBOARD_DIR = OUTPUT_DIR / "dashboard"

# Load summary files
key_findings = pd.read_csv(
    SUMMARY_DIR / "final_key_findings.csv"
)

data_quality = pd.read_csv(
    SUMMARY_DIR / "data_quality_report.csv"
)

state_bod = pd.read_csv(
    SUMMARY_DIR / "state_wise_bod_summary.csv"
)

state_fc = pd.read_csv(
    SUMMARY_DIR / "state_wise_fecal_coliform_summary.csv"
)

state_tc = pd.read_csv(
    SUMMARY_DIR / "state_wise_total_coliform_summary.csv"
)

# Dashboard setup
sns.set_theme(style="whitegrid")

print("====================================")
print("INDIAN RIVER WATER QUALITY DASHBOARD")
print("====================================")

print("\nAll summary files loaded successfully!")

print("\nKey Findings:")
print(key_findings)

print("\nData Quality Report:")
print(data_quality)

print("\nState-wise BOD Data:")
print(state_bod.head())

# ==========================================
# STEP 4: DASHBOARD KPI CARDS
# ==========================================

# Extract values from key findings

total_observations = int(
    key_findings.loc[
        key_findings["Analysis"] == "Total Observations",
        "Result"
    ].iloc[0]
)

total_states = int(
    key_findings.loc[
        key_findings["Analysis"] == "States Covered",
        "Result"
    ].iloc[0]
)

data_period = str(
    key_findings.loc[
        key_findings["Analysis"] == "Data Period",
        "Result"
    ].iloc[0]
)

duplicate_records = int(
    data_quality.loc[
        data_quality["Metric"] == "Duplicate Records",
        "Value"
    ].iloc[0]
)

# Create KPI dashboard

fig, axes = plt.subplots(1, 4, figsize=(16, 3))

kpis = [
    ("Total Observations", f"{total_observations:,}"),
    ("States Covered", str(total_states)),
    ("Duplicate Records", str(duplicate_records)),
    ("Data Period", data_period)
]

for ax, (label, value) in zip(axes, kpis):

    ax.set_facecolor("#EAF3F3")

    ax.text(
        0.5, 0.65, value,
        fontsize=24,
        fontweight="bold",
        ha="center",
        color="#123B46"
    )

    ax.text(
        0.5, 0.30, label,
        fontsize=11,
        ha="center",
        color="#345B63"
    )

    ax.set_xticks([])
    ax.set_yticks([])

    for spine in ax.spines.values():
        spine.set_visible(False)

fig.suptitle(
    "INDIAN RIVER WATER QUALITY DASHBOARD",
    fontsize=18,
    fontweight="bold"
)

plt.tight_layout()

# Save dashboard KPI image

plt.savefig(
    DASHBOARD_DIR / "dashboard_kpis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("KPI dashboard created successfully!")

# ==========================================
# STEP 5: STATE-WISE WATER QUALITY ANALYSIS
# ==========================================

fig, axes = plt.subplots(3, 1, figsize=(14, 16))

# BOD Chart
sns.barplot(
    data=state_bod,
    x="Average BOD",
    y="State",
    ax=axes[0],
    color="steelblue"
)

axes[0].set_title(
    "Average BOD Levels by State",
    fontsize=14,
    fontweight="bold"
)

axes[0].set_xlabel("Average BOD (mg/L)")
axes[0].set_ylabel("State")


# Fecal Coliform Chart
sns.barplot(
    data=state_fc,
    x="Average FC",
    y="State",
    ax=axes[1],
    color="darkorange"
)

axes[1].set_title(
    "Average Fecal Coliform Levels by State",
    fontsize=14,
    fontweight="bold"
)

axes[1].set_xlabel("Average FC (MPN/100mL; log scale)")
axes[1].set_ylabel("State")

# Log scale because values vary widely
axes[1].set_xscale("log")


# Total Coliform Chart
sns.barplot(
    data=state_tc,
    x="Average TC",
    y="State",
    ax=axes[2],
    color="seagreen"
)

axes[2].set_title(
    "Average Total Coliform Levels by State",
    fontsize=14,
    fontweight="bold"
)

axes[2].set_xlabel("Average TC (MPN/100mL; log scale)")
axes[2].set_ylabel("State")

axes[2].set_xscale("log")


plt.tight_layout()

plt.savefig(
    DASHBOARD_DIR / "state_wise_water_quality.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("State-wise charts created successfully!")


# STEP 6: MONTHLY WATER QUALITY TRENDS

monthly_bod = pd.read_csv(SUMMARY_DIR / "monthly_bod_summary.csv")
monthly_fc = pd.read_csv(SUMMARY_DIR / "monthly_fecal_coliform_summary.csv")
monthly_tc = pd.read_csv(SUMMARY_DIR / "monthly_total_coliform_summary.csv")

# Create three monthly trend charts
fig, axes = plt.subplots(3, 1, figsize=(15, 15))

# Monthly BOD trend
sns.lineplot(
    data=monthly_bod,
    x="Month Name",
    y="Average BOD",
    marker="o",
    ax=axes[0]
)
axes[0].set_title("Monthly Average BOD Trend")
axes[0].set_ylabel("Average BOD (mg/L)")

# Monthly Fecal Coliform trend
sns.lineplot(
    data=monthly_fc,
    x="Month Name",
    y="Average_FC",
    marker="o",
    ax=axes[1]
)
axes[1].set_title("Monthly Average Fecal Coliform Trend")
axes[1].set_ylabel("Average Fecal Coliform")

# Monthly Total Coliform trend
sns.lineplot(
    data=monthly_tc,
    x="Month Name",
    y="Average_TC",
    marker="o",
    ax=axes[2]
)
axes[2].set_title("Monthly Average Total Coliform Trend")
axes[2].set_ylabel("Average Total Coliform")

for ax in axes:
    ax.set_xlabel("Month")
    ax.tick_params(axis="x", rotation=45)

plt.tight_layout()

plt.savefig(
    DASHBOARD_DIR / "monthly_water_quality_trends.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Monthly trend charts created successfully!")


# STEP 7: CORRELATION ANALYSIS

correlation_df = pd.read_csv(
    SUMMARY_DIR / "bod_fecal_coliform_station_comparison.csv",
    float_precision="round_trip"
)

# Calculate Spearman correlation using Pandas and NumPy
bod_ranks = correlation_df["Average_BOD"].rank()
fc_ranks = correlation_df["Average_FC"].rank()

correlation_value = np.corrcoef(
    bod_ranks,
    fc_ranks
)[0, 1]

# Create scatter plot
plt.figure(figsize=(12, 7))

sns.scatterplot(
    data=correlation_df,
    x="Average_BOD",
    y="Average_FC",
    alpha=0.7
)

plt.title(
    f"BOD vs Fecal Coliform (Spearman Correlation: {correlation_value:.4f})"
)
plt.xlabel("Average BOD (mg/L)")
plt.ylabel("Average Fecal Coliform (MPN/100mL)")

plt.tight_layout()

plt.savefig(
    DASHBOARD_DIR / "correlation_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Spearman Correlation:", round(correlation_value, 4))
print("Correlation analysis chart created successfully!")

# STEP 8: KEY FINDINGS

key_findings = pd.read_csv(
    SUMMARY_DIR / "final_key_findings.csv"
)

print("\n========== KEY FINDINGS ==========")

for index, row in key_findings.iterrows():
    print(f"{row['Analysis']}: {row['Result']}")

print("Key findings loaded successfully!")


# STEP 9: PROFESSIONAL FINAL DASHBOARD

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import pandas as pd

# Load all required data
key_findings = pd.read_csv(SUMMARY_DIR / "final_key_findings.csv")

state_bod = pd.read_csv(SUMMARY_DIR / "state_wise_bod_summary.csv")
state_fc = pd.read_csv(SUMMARY_DIR / "state_wise_fecal_coliform_summary.csv")
state_tc = pd.read_csv(SUMMARY_DIR / "state_wise_total_coliform_summary.csv")

monthly_bod = pd.read_csv(SUMMARY_DIR / "monthly_bod_summary.csv")
monthly_fc = pd.read_csv(SUMMARY_DIR / "monthly_fecal_coliform_summary.csv")
monthly_tc = pd.read_csv(SUMMARY_DIR / "monthly_total_coliform_summary.csv")

correlation_df = pd.read_csv(
    SUMMARY_DIR / "bod_fecal_coliform_station_comparison.csv",
    float_precision="round_trip"
)

# Calculate Spearman correlation without SciPy
bod_ranks = correlation_df["Average_BOD"].rank()
fc_ranks = correlation_df["Average_FC"].rank()

correlation_value = np.corrcoef(bod_ranks, fc_ranks)[0, 1]

# Create dashboard layout
fig = plt.figure(figsize=(26, 21), facecolor="#F3F6FA")

gs = fig.add_gridspec(
    5, 12,
    height_ratios=[1.1, 1.15, 2.8, 2.8, 2.7],
    hspace=0.65,
    wspace=1.20,
    left=0.045,
    right=0.97,
    top=0.96,
    bottom=0.055
)

# --------------------------------
# 1. MAIN TITLE
# --------------------------------

ax_title = fig.add_subplot(gs[0, :])
ax_title.set_facecolor("#10264A")

ax_title.set_xticks([])
ax_title.set_yticks([])

for spine in ax_title.spines.values():
    spine.set_visible(False)

ax_title.text(
    0.5, 0.65,
    "INDIA RIVER WATER QUALITY ANALYSIS",
    ha="center",
    va="center",
    fontsize=28,
    fontweight="bold",
    color="#FFFFFF"
)

ax_title.text(
    0.5, 0.25,
    "Environmental Data Analytics | 10 States | 2021",
    ha="center",
    va="center",
    fontsize=15,
    color="#DCE6F5"
)

# --------------------------------
# 2. KPI CARDS
# --------------------------------

total_observations = int(
    key_findings.loc[
        key_findings["Analysis"] == "Total Observations", "Result"
    ].iloc[0]
)

total_states = int(
    key_findings.loc[
        key_findings["Analysis"] == "States Covered", "Result"
    ].iloc[0]
)

duplicate_records = int(
    data_quality.loc[
        data_quality["Metric"] == "Duplicate Records", "Value"
    ].iloc[0]
)

data_period = str(
    key_findings.loc[
        key_findings["Analysis"] == "Data Period", "Result"
    ].iloc[0]
)

kpis = [
    ("TOTAL OBSERVATIONS", f"{total_observations:,}", "#2463A6"),
    ("STATES COVERED", str(total_states), "#27804A"),
    ("DUPLICATE RECORDS", str(duplicate_records), "#D98216"),
    ("DATA PERIOD", data_period, "#8051A5")
]

for i, (label, value, color) in enumerate(kpis):
    ax = fig.add_subplot(gs[1, i*3:(i+1)*3])
    ax.set_facecolor("white")

    for spine in ax.spines.values():
        spine.set_color("#D9E1EC")

    ax.text(
        0.5, 0.64, value,
        ha="center", va="center",
        fontsize=27, fontweight="bold", color=color
    )

    ax.text(
        0.5, 0.25, label,
        ha="center", va="center",
        fontsize=12, fontweight="bold", color="#334155"
    )

    ax.set_xticks([])
    ax.set_yticks([])

# --------------------------------
# 3. STATE-WISE WATER QUALITY
# --------------------------------

state_charts = [
    (state_bod, "Average BOD", "STATE-WISE AVERAGE BOD", "#3973B9", False),
    (state_fc, "Average FC", "STATE-WISE FECAL COLIFORM", "#E88920", True),
    (state_tc, "Average TC", "STATE-WISE TOTAL COLIFORM", "#328458", True)
]

for i, (data, column, title, color, log_scale) in enumerate(state_charts):

    ax = fig.add_subplot(gs[2, i*4:(i+1)*4])

    plot_data = data.sort_values(column, ascending=True)

    ax.barh(
        plot_data["State"],
        plot_data[column],
        color=color,
        height=0.65
    )

    ax.set_title(title, fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel(column, fontsize=11)
    ax.set_ylabel("State", fontsize=10)

    if log_scale:
        ax.set_xscale("log")

    ax.tick_params(axis="both", labelsize=9)
    ax.grid(axis="x", alpha=0.25)
    ax.set_axisbelow(True)

# --------------------------------
# 4. MONTHLY WATER QUALITY TRENDS
# --------------------------------

monthly_charts = [
    (monthly_bod, "Average BOD", "MONTHLY AVERAGE BOD", "#3973B9"),
    (monthly_fc, "Average_FC", "MONTHLY FECAL COLIFORM", "#E88920"),
    (monthly_tc, "Average_TC", "MONTHLY TOTAL COLIFORM", "#328458")
]

for i, (data, column, title, color) in enumerate(monthly_charts):

    ax = fig.add_subplot(gs[3, i*4:(i+1)*4])

    plot_data = data.sort_values("Month")

    ax.plot(
        plot_data["Month Name"],
        plot_data[column],
        marker="o",
        markersize=7,
        linewidth=2.5,
        color=color
    )

    ax.set_title(title, fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Month", fontsize=11)
    ax.set_ylabel(column, fontsize=10)

    ax.tick_params(axis="x", rotation=40, labelsize=9)
    ax.tick_params(axis="y", labelsize=9)
    ax.grid(alpha=0.25)

# --------------------------------
# 5. CORRELATION ANALYSIS
# --------------------------------

ax_corr = fig.add_subplot(gs[4, :6])

valid_data = correlation_df[
    ["Average_BOD", "Average_FC"]
].dropna()

valid_data = valid_data[valid_data["Average_FC"] > 0]

ax_corr.scatter(
    valid_data["Average_BOD"],
    valid_data["Average_FC"],
    alpha=0.55,
    s=35,
    color="#3973B9"
)

ax_corr.set_yscale("log")

ax_corr.set_title(
    f"BOD vs FECAL COLIFORM | SPEARMAN: {correlation_value:.4f}",
    fontsize=14,
    fontweight="bold",
    pad=12
)

ax_corr.set_xlabel("Average BOD (mg/L)", fontsize=11)
ax_corr.set_ylabel("Average Fecal Coliform (MPN/100mL)", fontsize=11)
ax_corr.grid(alpha=0.25)

# --------------------------------
# 6. KEY FINDINGS
# --------------------------------

ax_findings = fig.add_subplot(gs[4, 6:])
ax_findings.set_facecolor("white")

ax_findings.set_xticks([])
ax_findings.set_yticks([])

for spine in ax_findings.spines.values():
    spine.set_color("#D9E1EC")
    spine.set_linewidth(1.2)

ax_findings.set_title(
    "KEY FINDINGS",
    fontsize=18,
    fontweight="bold",
    color="#10264A",
    pad=15
)

findings_text = ""

for _, row in key_findings.iterrows():
    findings_text += f"• {row['Analysis']}: {row['Result']}\n"

ax_findings.text(
    0.05, 0.94,
    findings_text,
    transform=ax_findings.transAxes,
    fontsize=14,
    verticalalignment="top",
    linespacing=1.5,
    color="#263449"
)

# --------------------------------
# 7. FOOTER
# --------------------------------

fig.text(
    0.5, 0.018,
    "DATA SOURCE: 2021 RIVER WATER QUALITY MONITORING DATA"
    " | BOD: ORGANIC POLLUTION INDICATOR"
    " | FC & TC: MICROBIAL CONTAMINATION INDICATORS",
    ha="center",
    fontsize=10,
    color="#526174"
)

# Save final dashboard
plt.savefig(
    DASHBOARD_DIR / "final_dashboard.png",
    dpi=300,
    facecolor=fig.get_facecolor(),
    bbox_inches="tight"
)

plt.show()

print("FINAL PROFESSIONAL DASHBOARD CREATED SUCCESSFULLY!")
