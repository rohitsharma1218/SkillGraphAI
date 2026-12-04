
from pathlib import Path
import pandas as pd
import re
from collections import Counter

ROOT = Path(__file__).resolve().parent

job_file = (
    ROOT / "data/job_market/"
    / "indian-job-market-dataset-2025.xlsx"
)

df = pd.read_excel(job_file)

career_keywords = {
    "AI Engineer": ["AI Engineer", "Artificial Intelligence Engineer"],
    "Automation Engineer": ["Automation Engineer", "RPA Developer"],
    "Cloud Engineer": ["Cloud Engineer", "Cloud Architect"],
    "DevOps Engineer": ["DevOps Engineer", "Site Reliability Engineer"],
    "Embedded Systems Engineer": ["Embedded Systems Engineer", "Embedded Engineer"],
    "IT Support Engineer": ["IT Support Engineer", "Technical Support Engineer"],
    "Penetration Tester": ["Penetration Tester", "Security Tester"],
    "SOC Analyst": ["SOC Analyst", "Security Operations Center"]
}

def extract_skills(series):
    counter = Counter()

    for value in series.dropna():
        for skill in re.split(r"[,;|]", str(value)):
            skill = skill.strip().strip("[]'\"")
            if len(skill) > 1:
                counter[skill] += 1

    return counter.most_common(15)

for career, keywords in career_keywords.items():

    mask = df["title"].str.contains(
        "|".join(re.escape(word) for word in keywords),
        case=False,
        na=False,
        regex=True
    )

    matches = df[mask]

    print("\n" + "=" * 50)
    print(career)
    print("Matching job postings:", len(matches))

    if len(matches):
        print("Common job titles:")
        print(matches["title"].value_counts().head(8).to_string())

        print("\nCommon skills:")
        print(extract_skills(matches["tagsAndSkills"]))
    else:
        print("No matching job postings found.")
