"""
analysis.py
EdTech Market Research & Product Gap Analysis
Bharat Tyagi — BITS Pilani

Steps:
1. Load survey responses + competitor matrix
2. Analyse pain points, platform popularity, willingness to pay
3. Score feature gaps across platforms
4. Build prioritised feature recommendation matrix
5. Export everything to a formatted Excel report
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

# ── 0. Setup ─────────────────────────────────────────────────────────────────
os.makedirs("outputs", exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "axes.spines.top": False,
                     "axes.spines.right": False})

# ── 1. Load data ──────────────────────────────────────────────────────────────
survey = pd.read_csv("data/survey_responses.csv")
matrix = pd.read_csv("data/competitor_matrix.csv")

print("=" * 60)
print("EDTECH MARKET RESEARCH — ANALYSIS REPORT")
print("=" * 60)
print(f"\nSurvey respondents : {len(survey)}")
print(f"Platforms analysed : {len(matrix)}")

# ── 2. Survey Analysis ────────────────────────────────────────────────────────

# 2a. Platform popularity
platform_counts = survey["primary_platform"].value_counts()
print("\n[A] Primary Platform Usage:")
print(platform_counts.to_string())

# 2b. Pain point frequency
pain_counts = survey["top_pain_point"].value_counts()
print("\n[B] Top Pain Points:")
print(pain_counts.to_string())

# 2c. Most wished features
wish_counts = survey["most_wished_feature"].value_counts()
print("\n[C] Most Wished Features:")
print(wish_counts.to_string())

# 2d. Avg satisfaction by platform
satisfaction = (
    survey.groupby("primary_platform")["satisfaction_score"]
    .mean()
    .round(2)
    .sort_values()
    .reset_index()
)
satisfaction.columns = ["Platform", "Avg Satisfaction (1-5)"]
print("\n[D] Average Satisfaction by Platform:")
print(satisfaction.to_string(index=False))

# 2e. Willingness to pay
wtp = survey["willingness_to_pay"].value_counts().reset_index()
wtp.columns = ["Price Range", "Count"]
print("\n[E] Willingness to Pay:")
print(wtp.to_string(index=False))

# 2f. Would switch for better UX
switch = survey["would_switch_for_better_ux"].value_counts()
print("\n[F] Would Switch Platform for Better UX?")
print(switch.to_string())

# ── 3. Competitor Feature Gap Analysis ───────────────────────────────────────

feature_cols = [
    "free_tier", "offline_download", "peer_study_rooms",
    "adaptive_revision", "doubt_solving_community",
    "mock_test_series", "progress_dashboard"
]

# Convert Yes/No to 1/0
feature_df = matrix[["platform"] + feature_cols].copy()
for col in feature_cols:
    feature_df[col] = feature_df[col].map({"Yes": 1, "No": 0})

# Gap score = features NOT offered (0s) — higher = bigger gap
feature_df["gap_score"] = feature_df[feature_cols].apply(lambda r: (r == 0).sum(), axis=1)

# Coverage = % of platforms offering each feature
coverage = feature_df[feature_cols].mean().sort_values()
print("\n[G] Feature Coverage Across All Platforms (% offering it):")
for feat, val in coverage.items():
    print(f"  {feat:35s}: {val*100:.0f}%")

# ── 4. Feature Priority Matrix ────────────────────────────────────────────────
# Impact = how many survey respondents wished for it (demand score)
# Effort = rough implementation complexity (manually set, explainable)

feature_map = {
    "peer_study_rooms":         {"label": "Peer Study Rooms",          "wished_keyword": "Peer study rooms"},
    "adaptive_revision":        {"label": "Adaptive Revision (Anki)",   "wished_keyword": "Adaptive revision"},
    "doubt_solving_community":  {"label": "Doubt Solving Community",    "wished_keyword": "AI-powered doubt"},
    "mock_test_series":         {"label": "Mock Test Series",           "wished_keyword": "Integrated mock test"},
    "progress_dashboard":       {"label": "Progress Dashboard",         "wished_keyword": "Progress dashboard"},
    "offline_download":         {"label": "Better Offline Mode",        "wished_keyword": "Better offline"},
}

effort_scores = {
    "peer_study_rooms": 3,
    "adaptive_revision": 4,
    "doubt_solving_community": 4,
    "mock_test_series": 2,
    "progress_dashboard": 2,
    "offline_download": 3,
}  # 1=low effort, 5=high effort

priority_rows = []
for feat, meta in feature_map.items():
    demand = wish_counts.get(meta["wished_keyword"], 0)
    availability = feature_df[feat].mean()          # % platforms offering it
    gap = 1 - availability                           # gap = 1 - availability
    impact = round(demand * 0.6 + gap * 4, 2)       # weighted impact score
    effort = effort_scores[feat]
    priority = round(impact / effort, 2)             # higher = better ROI
    priority_rows.append({
        "Feature": meta["label"],
        "User Demand (survey votes)": demand,
        "Platform Coverage (%)": f"{availability*100:.0f}%",
        "Gap Score (0-1)": round(gap, 2),
        "Impact Score": impact,
        "Effort (1-5)": effort,
        "Priority Score (Impact/Effort)": priority,
    })

priority_df = pd.DataFrame(priority_rows).sort_values(
    "Priority Score (Impact/Effort)", ascending=False
).reset_index(drop=True)
priority_df.index += 1

print("\n[H] Feature Priority Matrix (sorted by ROI):")
print(priority_df[["Feature", "User Demand (survey votes)",
                    "Platform Coverage (%)", "Priority Score (Impact/Effort)"]].to_string())

# ── 5. Charts ─────────────────────────────────────────────────────────────────

# Chart 1: Pain point frequency
fig, ax = plt.subplots(figsize=(10, 5))
colors_bar = ["#e63946" if i < 3 else "#457b9d" for i in range(len(pain_counts))]
bars = ax.barh(pain_counts.index[::-1], pain_counts.values[::-1], color=colors_bar[::-1], edgecolor="white")
ax.set_xlabel("Number of Respondents", fontsize=10)
ax.set_title("Top Pain Points — EdTech Survey (n=20)", fontsize=12, fontweight="bold", pad=12)
for bar, val in zip(bars, pain_counts.values[::-1]):
    ax.text(bar.get_width() + 0.05, bar.get_y() + bar.get_height()/2,
            str(val), va="center", fontsize=9)
red_patch = mpatches.Patch(color="#e63946", label="Top 3 Pain Points")
blue_patch = mpatches.Patch(color="#457b9d", label="Other Pain Points")
ax.legend(handles=[red_patch, blue_patch], fontsize=9)
plt.tight_layout()
plt.savefig("outputs/pain_points.png", dpi=150, bbox_inches="tight")
plt.close()

# Chart 2: Feature coverage gap
fig, ax = plt.subplots(figsize=(9, 4))
feat_labels = [f.replace("_", " ").title() for f in coverage.index]
gap_vals = [(1 - v) * 100 for v in coverage.values]
bar_colors = ["#e63946" if g > 70 else "#f4a261" if g > 40 else "#2a9d8f" for g in gap_vals]
bars = ax.bar(feat_labels, gap_vals, color=bar_colors, edgecolor="white", width=0.6)
ax.set_ylabel("% of Platforms NOT Offering Feature", fontsize=10)
ax.set_title("Feature Gap — % Platforms Missing Each Feature", fontsize=12, fontweight="bold", pad=12)
ax.set_ylim(0, 110)
ax.axhline(70, linestyle="--", color="#e63946", alpha=0.5, linewidth=1, label="High gap threshold (70%)")
ax.legend(fontsize=9)
for bar, val in zip(bars, gap_vals):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.5,
            f"{val:.0f}%", ha="center", fontsize=9, fontweight="bold")
plt.xticks(rotation=20, ha="right", fontsize=9)
plt.tight_layout()
plt.savefig("outputs/feature_gap.png", dpi=150, bbox_inches="tight")
plt.close()

# Chart 3: Feature priority scatter (impact vs effort)
fig, ax = plt.subplots(figsize=(8, 5))
impacts = priority_df["Impact Score"].values
efforts = priority_df["Effort (1-5)"].values
labels  = priority_df["Feature"].values
scatter_colors = ["#e63946" if p > 1.5 else "#f4a261" if p > 1.0 else "#457b9d"
                  for p in priority_df["Priority Score (Impact/Effort)"].values]
ax.scatter(efforts, impacts, c=scatter_colors, s=180, zorder=3, edgecolors="white", linewidths=1.5)
for i, lbl in enumerate(labels):
    ax.annotate(lbl, (efforts[i], impacts[i]), textcoords="offset points",
                xytext=(6, 4), fontsize=8.5)
ax.axvline(3, linestyle="--", color="#cccccc", linewidth=1)
ax.axhline(np.median(impacts), linestyle="--", color="#cccccc", linewidth=1)
ax.set_xlabel("Implementation Effort (1=Low, 5=High)", fontsize=10)
ax.set_ylabel("Impact Score", fontsize=10)
ax.set_title("Feature Priority Matrix — Impact vs. Effort", fontsize=12, fontweight="bold", pad=12)
high = mpatches.Patch(color="#e63946", label="High Priority")
med  = mpatches.Patch(color="#f4a261", label="Medium Priority")
low  = mpatches.Patch(color="#457b9d", label="Low Priority")
ax.legend(handles=[high, med, low], fontsize=9)
plt.tight_layout()
plt.savefig("outputs/priority_matrix.png", dpi=150, bbox_inches="tight")
plt.close()

print("\nCharts saved to outputs/")

# ── 6. Export Excel Report ────────────────────────────────────────────────────
from openpyxl import load_workbook
from openpyxl.styles import (Font, PatternFill, Alignment, Border, Side,
                              GradientFill)
from openpyxl.drawing.image import Image as XLImage
from openpyxl.utils import get_column_letter

xl_path = "outputs/EdTech_Analysis_Report.xlsx"

with pd.ExcelWriter(xl_path, engine="openpyxl") as writer:
    # Sheet 1: Survey Raw
    survey.to_excel(writer, sheet_name="Survey Raw", index=False)

    # Sheet 2: Platform Popularity
    platform_counts.reset_index().rename(
        columns={"index": "Platform", "primary_platform": "Count"}
    ).to_excel(writer, sheet_name="Platform Popularity", index=False)

    # Sheet 3: Pain Points
    pain_counts.reset_index().rename(
        columns={"index": "Pain Point", "top_pain_point": "Count"}
    ).to_excel(writer, sheet_name="Pain Points", index=False)

    # Sheet 4: Competitor Matrix
    matrix.to_excel(writer, sheet_name="Competitor Matrix", index=False)

    # Sheet 5: Feature Gap
    gap_out = coverage.reset_index()
    gap_out.columns = ["Feature", "Coverage (0-1)"]
    gap_out["Gap (%)"] = ((1 - gap_out["Coverage (0-1)"]) * 100).round(0).astype(int)
    gap_out.to_excel(writer, sheet_name="Feature Gap", index=False)

    # Sheet 6: Priority Matrix
    priority_df.to_excel(writer, sheet_name="Priority Matrix", index=True)

    # Sheet 7: Satisfaction
    satisfaction.to_excel(writer, sheet_name="Satisfaction", index=False)

# ── Style the workbook ────────────────────────────────────────────────────────
wb = load_workbook(xl_path)

HEADER_FILL   = PatternFill("solid", fgColor="1A1A2E")
HEADER_FONT   = Font(bold=True, color="FFFFFF", size=10)
ALT_FILL      = PatternFill("solid", fgColor="EEF0F3")
BORDER_SIDE   = Side(style="thin", color="CCCCCC")
CELL_BORDER   = Border(left=BORDER_SIDE, right=BORDER_SIDE,
                        top=BORDER_SIDE, bottom=BORDER_SIDE)
CENTER        = Alignment(horizontal="center", vertical="center")
WRAP          = Alignment(wrap_text=True, vertical="center")

def style_sheet(ws, col_widths=None):
    for i, row in enumerate(ws.iter_rows()):
        for cell in row:
            cell.border = CELL_BORDER
            if i == 0:
                cell.fill   = HEADER_FILL
                cell.font   = HEADER_FONT
                cell.alignment = CENTER
            else:
                cell.alignment = WRAP
                if i % 2 == 0:
                    cell.fill = ALT_FILL
    if col_widths:
        for col_letter, width in col_widths.items():
            ws.column_dimensions[col_letter].width = width
    ws.freeze_panes = "A2"

style_sheet(wb["Survey Raw"],
    {"A":8,"B":12,"C":6,"D":18,"E":18,"F":8,"G":32,"H":28,"I":18,"J":10,"K":14})
style_sheet(wb["Platform Popularity"],  {"A":22,"B":8})
style_sheet(wb["Pain Points"],          {"A":40,"B":8})
style_sheet(wb["Competitor Matrix"],    {get_column_letter(i+1): 16 for i in range(14)})
style_sheet(wb["Feature Gap"],          {"A":30,"B":16,"C":10})
style_sheet(wb["Priority Matrix"],      {"A":5,"B":28,"C":20,"D":18,"E":12,"F":14,"G":14,"H":22})
style_sheet(wb["Satisfaction"],         {"A":22,"B":22})

# Add charts images to a new sheet
img_ws = wb.create_sheet("Charts")
img_ws.sheet_view.showGridLines = False
for row in img_ws.iter_rows():
    for cell in row:
        cell.fill = PatternFill("solid", fgColor="FFFFFF")

img_ws["A1"] = "EdTech Analysis — Visual Insights"
img_ws["A1"].font = Font(bold=True, size=14, color="1A1A2E")

chart_files = [
    ("outputs/pain_points.png",   "A3"),
    ("outputs/feature_gap.png",   "A28"),
    ("outputs/priority_matrix.png", "A53"),
]
for img_path, anchor in chart_files:
    img = XLImage(img_path)
    img.width  = 680
    img.height = 340
    img_ws.add_image(img, anchor)

wb.save(xl_path)
print(f"\nExcel report saved → {xl_path}")
print("\nANALYSIS COMPLETE.")
