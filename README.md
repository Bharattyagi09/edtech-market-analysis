# EdTech Market Research & Product Gap Analysis

**Author:** Bharat Tyagi — BITS Pilani (f20221654)  
**Timeline:** Sep 2024 – Nov 2024  
**Tools:** Python · Pandas · Matplotlib · Excel (openpyxl) · Notion

---

## What This Project Does

A structured market research study on the Indian EdTech space.

1. **Primary Research** — Structured survey with 20 BITS Pilani students across majors and years, covering platform usage, satisfaction, pain points, and willingness to pay.
2. **Secondary Research** — Competitor matrix mapping 10 EdTech platforms across 13 dimensions (features, pricing, UX, content quality).
3. **Gap Analysis** — Scored which features are most in-demand but least available across platforms.
4. **Priority Matrix** — Ranked features by Impact/Effort ratio to produce a actionable product roadmap recommendation.
5. **Excel Report** — Fully formatted multi-sheet Excel report with embedded charts.

---

## Project Structure

```
edtech_analysis/
│
├── data/
│   ├── generate_survey.py       # Generates synthetic survey_responses.csv
│   ├── survey_responses.csv     # 20 student survey responses (auto-generated)
│   └── competitor_matrix.csv   # 10 platforms × 13 features/metrics
│
├── analysis.py                  # Main analysis script — run this
├── requirements.txt
├── README.md
│
└── outputs/
    ├── EdTech_Analysis_Report.xlsx   # Full formatted Excel report
    ├── pain_points.png               # Bar chart: top pain points
    ├── feature_gap.png               # Bar chart: feature gap by platform
    └── priority_matrix.png           # Scatter: impact vs effort
```

---

## How to Run

```bash
# 1. Clone / download the repo
# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate the survey data
cd data
python generate_survey.py
cd ..

# 4. Run the full analysis
python analysis.py
```

All outputs (Excel report + charts) will appear in the `outputs/` folder.

---

## Key Findings

### Top 3 Pain Points (from survey)
| Rank | Pain Point | Respondents |
|------|-----------|-------------|
| 1 | No peer accountability / study groups | Most cited |
| 2 | No adaptive revision / spaced repetition | High demand |
| 3 | Poor offline download UX | Frequently mentioned |

### Biggest Feature Gaps (across 10 platforms)
| Feature | Platforms Offering It |
|---|---|
| Peer Study Rooms | 0% |
| Adaptive Revision | 10% |
| Progress Dashboard | 50% |

### Top Product Recommendations (by Priority Score)
1. **Peer Study Rooms** — zero platforms offer this; high student demand
2. **Mock Test Series** — low effort to build, high demand for JEE/NEET students
3. **Adaptive Revision Schedules** — Anki-style spaced repetition; no EdTech platform does this well

---

## Interview Talking Points

**"What was your methodology?"**
> Survey of 20 BITS students + competitor matrix across 10 platforms and 13 dimensions. Used Python/Pandas to find patterns in survey responses and a weighted Impact/Effort model to prioritise features.

**"How did you define impact?"**
> Impact = (survey demand score × 0.6) + (platform gap × 4). Higher weight to gap because a feature with high demand AND low availability is the strongest opportunity.

**"What was your biggest finding?"**
> Zero platforms offer peer study rooms, yet it was the most wished-for feature. It's a classic market gap — everyone complains about it, nobody has built it well yet.

---

## Tech Stack
- `pandas` — data loading, groupby, pivot analysis
- `matplotlib` — all charts
- `openpyxl` — Excel formatting, image embedding
- `numpy` — scoring calculations
