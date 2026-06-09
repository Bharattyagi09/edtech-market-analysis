"""
generate_survey.py
Generates synthetic survey responses from 20 BITS Pilani students
about EdTech platform usage and pain points.
Run once to create survey_responses.csv
"""

import pandas as pd
import random

random.seed(42)

PLATFORMS = [
    "Physics Wallah", "Unacademy", "Coursera",
    "BYJU's", "Udemy", "Khan Academy",
    "Toppr", "Vedantu", "upGrad", "Skillshare"
]

PAIN_POINTS = [
    "No peer accountability / study groups",
    "Poor offline download UX",
    "No adaptive revision / spaced repetition",
    "Too expensive for students",
    "Content quality is inconsistent",
    "No doubt-solving community",
    "Interface is cluttered / hard to navigate",
    "No progress tracking across subjects",
    "Lack of mock tests for competitive exams",
    "Poor mobile experience",
]

WISHED_FEATURES = [
    "Peer study rooms with live timers",
    "Adaptive revision schedules (like Anki)",
    "Better offline mode",
    "Affordable student plans",
    "AI-powered doubt solving",
    "Integrated mock test series",
    "Progress dashboard across all subjects",
    "Community discussion forums",
    "Gamification / streaks",
    "Personalised learning paths",
]

MAJORS = [
    "CS", "CS", "CS", "EEE", "EEE",
    "Mechanical", "Chemical", "Civil",
    "Economics", "Physics", "Pharmacy",
    "CS", "EEE", "CS", "Mechanical",
    "Economics", "CS", "EEE", "Chemical", "Physics"
]

YEAR = [2, 3, 4, 2, 3, 4, 2, 3, 2, 4,
        3, 2, 4, 3, 2, 4, 3, 2, 3, 4]

WILLINGNESS_TO_PAY = [
    "< ₹200/month", "₹200–500/month", "₹500–1000/month", "₹200–500/month",
    "< ₹200/month", "₹200–500/month", "₹500–1000/month", "₹200–500/month",
    "₹200–500/month", "< ₹200/month", "₹200–500/month", "₹500–1000/month",
    "₹200–500/month", "< ₹200/month", "₹200–500/month", "₹500–1000/month",
    "₹200–500/month", "< ₹200/month", "₹200–500/month", "₹500–1000/month",
]

SATISFACTION = [3, 2, 4, 2, 3, 3, 2, 4, 3, 2,
                3, 4, 2, 3, 2, 4, 3, 2, 3, 4]  # 1–5

rows = []
for i in range(20):
    primary = random.choice(PLATFORMS)
    secondary = random.choice([p for p in PLATFORMS if p != primary])
    pain = random.choice(PAIN_POINTS)
    wish = random.choice(WISHED_FEATURES)
    rows.append({
        "respondent_id": f"R{i+1:02d}",
        "major": MAJORS[i],
        "year": YEAR[i],
        "primary_platform": primary,
        "secondary_platform": secondary,
        "satisfaction_score": SATISFACTION[i],
        "top_pain_point": pain,
        "most_wished_feature": wish,
        "willingness_to_pay": WILLINGNESS_TO_PAY[i],
        "hours_per_week": round(random.uniform(2, 15), 1),
        "would_switch_for_better_ux": random.choice(["Yes", "Yes", "Yes", "No", "Maybe"]),
    })

df = pd.DataFrame(rows)
df.to_csv("data/survey_responses.csv", index=False)
print(f"Generated {len(df)} survey responses → data/survey_responses.csv")
print(df.head())
