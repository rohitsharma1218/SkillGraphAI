
from pathlib import Path
import json
import joblib
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "student_career_model_small.joblib"

model = joblib.load(MODEL_PATH)
CAREER_DATA_PATH = BASE_DIR / "career_data" / "career_knowledge.json"

with open(CAREER_DATA_PATH, "r", encoding="utf-8") as f:
    career_data = json.load(f)

CAREER_PROFILES = {
    career["name"]: career
    for career in career_data["careers"]
}

MODEL_FEATURES = [
    "University_Year",
    "Major",
    "Attendance_Percentage",
    "Study_Hours_Per_Week",
    "CGPA",
    "Academic_Performance",
    "Programming_Skill",
    "Projects_Completed",
    "Certifications",
    "Hackathons",
    "Leadership_Experience",
    "Communication_Skills",
    "Teamwork",
    "Problem_Solving",
    "English_Proficiency",
]



def recommend_careers(profile):

    input_data = pd.DataFrame(
        [[profile.get(feature) for feature in MODEL_FEATURES]],
        columns=MODEL_FEATURES
    )

    probabilities = model.predict_proba(input_data)[0]

    ranked_indices = probabilities.argsort()[::-1][:3]

    recommendations = []

    for index in ranked_indices:
        career = model.classes_[index]

        career_info = CAREER_PROFILES.get(str(career), {})

        recommendations.append({
            "career": str(career),
            "match_percentage": round(
                float(probabilities[index]) * 100, 2
            ),
            "description": career_info.get("description", ""),
            "technical_skills": career_info.get("technical_skills", []),
            "soft_skills": career_info.get("soft_skills", []),
            "career_guidance": career_info.get("career_guidance", {})
        })

    return recommendations
