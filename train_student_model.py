
from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    classification_report,
    top_k_accuracy_score
)

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data/raw/student_career_success_dataset.csv"
MODEL_DIR = ROOT / "models"
MODEL_DIR.mkdir(exist_ok=True)

print("Loading student dataset...")
df = pd.read_csv(DATA)

# Remove records that do not have a career label
df = df[df["Career_Field"] != "Not Placed"].copy()

# Only use information available before placement
features = [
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
    "English_Proficiency"
]

X = df[features].copy()
y = df["Career_Field"]

numeric = X.select_dtypes(include=np.number).columns.tolist()
categorical = X.select_dtypes(exclude=np.number).columns.tolist()

numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median"))
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer([
    ("numeric", numeric_pipeline, numeric),
    ("categorical", categorical_pipeline, categorical)
])

model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=150,
        max_depth=15,
        min_samples_leaf=5,
        class_weight="balanced_subsample",
        random_state=42,
        n_jobs=-1
    ))
])

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training model...")
model.fit(X_train, y_train)

predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)

accuracy = accuracy_score(y_test, predictions)
weighted_f1 = f1_score(y_test, predictions, average="weighted")
macro_f1 = f1_score(y_test, predictions, average="macro")

top3 = top_k_accuracy_score(
    y_test,
    probabilities,
    k=3,
    labels=model.classes_
)

print("\n========== MODEL RESULTS ==========")
print("Accuracy:", round(accuracy * 100, 2), "%")
print("Weighted F1:", round(weighted_f1 * 100, 2), "%")
print("Macro F1:", round(macro_f1 * 100, 2), "%")
print("Top-3 accuracy:", round(top3 * 100, 2), "%")

report = classification_report(
    y_test,
    predictions,
    zero_division=0
)

print("\nCLASSIFICATION REPORT")
print(report)

joblib.dump(model, MODEL_DIR / "student_career_model_small.joblib")

with open(MODEL_DIR / "student_model_metrics_small.json", "w") as f:
    json.dump({
        "accuracy": accuracy,
        "weighted_f1": weighted_f1,
        "macro_f1": macro_f1,
        "top_3_accuracy": top3,
        "features": features,
        "classes": model.classes_.tolist()
    }, f, indent=4)

with open(MODEL_DIR / "student_classification_report.txt", "w") as f:
    f.write(report)

print("\nStudent model saved separately.")
