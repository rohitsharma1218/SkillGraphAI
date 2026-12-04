
from pathlib import Path
import pandas as pd
import joblib

from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.dummy import DummyClassifier
from sklearn.metrics import make_scorer, f1_score

ROOT = Path(__file__).resolve().parent

df = pd.read_csv(
    ROOT / "data/raw/student_career_success_dataset.csv"
)

df = df[df["Career_Field"] != "Not Placed"].copy()

model = joblib.load(
    ROOT / "models/student_career_model.joblib"
)

features = [
    "University_Year", "Major", "Attendance_Percentage",
    "Study_Hours_Per_Week", "CGPA", "Academic_Performance",
    "Programming_Skill", "Projects_Completed", "Certifications",
    "Hackathons", "Leadership_Experience", "Communication_Skills",
    "Teamwork", "Problem_Solving", "English_Proficiency"
]

X = df[features]
y = df["Career_Field"]

cv = StratifiedKFold(
    n_splits=3,
    shuffle=True,
    random_state=42
)

print("Validating student model across 3 folds...")

scores = cross_validate(
    model,
    X,
    y,
    cv=cv,
    scoring={
        "accuracy": "accuracy",
        "weighted_f1": "f1_weighted",
        "macro_f1": "f1_macro"
    },
    n_jobs=1
)

print("\nSTUDENT MODEL CROSS-VALIDATION")
for metric in ["accuracy", "weighted_f1", "macro_f1"]:
    values = scores[f"test_{metric}"]
    print(
        f"{metric}: {values.mean() * 100:.2f}% "
        f"(+/- {values.std() * 100:.2f}%)"
    )

baseline = DummyClassifier(strategy="most_frequent")

baseline_scores = cross_validate(
    baseline,
    X,
    y,
    cv=cv,
    scoring="accuracy"
)

print("\nBASELINE ACCURACY:")
print(
    round(baseline_scores["test_score"].mean() * 100, 2),
    "%"
)
