
import json
import sqlite3
from datetime import datetime
from pathlib import Path
import os

from flask import Flask, jsonify, render_template, request

from recommendation_engine import recommend_careers


app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DATABASE = (
    Path("/tmp/skillgraph.db")
    if os.environ.get("VERCEL")
    else BASE_DIR / "skillgraph.db"
)

app.config["JSON_SORT_KEYS"] = False


# DATABASE

def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS skillgraph_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                profile TEXT NOT NULL,
                recommendations TEXT NOT NULL
            )
        """)


initialize_database()


# HELPERS

def get_number(value, default, minimum, maximum):
    try:
        number = float(value)
        return max(minimum, min(number, maximum))
    except (TypeError, ValueError):
        return default


def get_integer(value, default, minimum, maximum):
    try:
        number = int(float(value))
        return max(minimum, min(number, maximum))
    except (TypeError, ValueError):
        return default


def get_list(value):
    if isinstance(value, list):
        return value

    if isinstance(value, str) and value.strip():
        return [value.strip()]

    return []


# PROFILE VALIDATION

def validate_profile(data):

    if not isinstance(data, dict):
        raise ValueError("Invalid profile data.")

    cgpa = get_number(data.get("CGPA"), 0, 0, 4)

    profile = {
        "University_Year": str(
    data.get("University_Year") or "Sophomore"
),

        "Major": str(
    data.get("Major") or "Computer Science"
),
        "Attendance_Percentage": get_number(
            data.get("Attendance_Percentage"), 75, 0, 100
        ),

        "Study_Hours_Per_Week": get_number(
            data.get("Study_Hours_Per_Week"), 10, 0, 100
        ),

        "CGPA": cgpa,

        "Academic_Performance": str(
            data.get("Academic_Performance") or "Average"
        ),

        "Programming_Skill": get_integer(
            data.get("Programming_Skill"), 5, 1, 10
        ),

        "Projects_Completed": get_integer(
            data.get("Projects_Completed"), 0, 0, 100
        ),

        "Certifications": get_integer(
            data.get("Certifications"), 0, 0, 100
        ),

        "Hackathons": get_integer(
            data.get("Hackathons"), 0, 0, 100
        ),

        "Leadership_Experience": str(
            data.get("Leadership_Experience") or "No"
        ),

        "Communication_Skills": get_integer(
            data.get("Communication_Skills"), 5, 1, 10
        ),

        "Teamwork": get_integer(
            data.get("Teamwork"), 5, 1, 10
        ),

        "Problem_Solving": get_integer(
            data.get("Problem_Solving"), 5, 1, 10
        ),

        "English_Proficiency": str(
            data.get("English_Proficiency") or "Intermediate"
        ),

        # Additional user information
        "CGPA_Out_Of_10": get_number(
            data.get("CGPA_Out_Of_10"), cgpa * 2.5, 0, 10
        ),

        "Highest_qualification": str(
            data.get("Highest_qualification") or "UG"
        ),

        "Specialization": str(
            data.get("Specialization") or "Computer Science"
        ),

        "Stream": str(
            data.get("Stream") or data.get("Major") or "Computer Science"
        ),

        "Current_Academic_Level": str(
            data.get("Current_Academic_Level") or "Student"
        ),

        "Technical_Skills": get_list(data.get("Technical_Skills")),
        "Projects_Details": get_list(data.get("Projects_Details")),

        "Development_Fields": get_list(data.get("Development_Fields")),

        "Experiences": get_list(data.get("Experiences")),

        "Achievements_Details": get_list(
            data.get("Achievements_Details")
        ),
    }

    return profile


# HOME

@app.route("/")
def home():
    return render_template("index.html")


# PREDICTION

@app.route("/api/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "success": False,
                "error": "Please submit valid profile information."
            }), 400

        profile = validate_profile(data)

        recommendations = recommend_careers(profile)

        if not recommendations:
            return jsonify({
                "success": False,
                "error": "No career recommendations could be generated."
            }), 500

        with get_db_connection() as connection:
            connection.execute("""
                INSERT INTO skillgraph_history
                (created_at, profile, recommendations)
                VALUES (?, ?, ?)
            """, (
                datetime.now().isoformat(timespec="seconds"),
                json.dumps(profile, default=str),
                json.dumps(recommendations, default=str)
            ))

        return jsonify({
            "success": True,
            "recommendations": recommendations,
            "careers": recommendations
        })

    except ValueError as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 400

    except Exception:
        app.logger.exception("Career prediction failed")

        return jsonify({
            "success": False,
            "error": "Career prediction failed. Please check the backend logs."
        }), 500


# HISTORY

@app.route("/api/predictions", methods=["GET"])
def get_predictions():

    try:
        with get_db_connection() as connection:
            rows = connection.execute("""
                SELECT id, created_at, profile, recommendations
                FROM skillgraph_history
                ORDER BY id DESC
            """).fetchall()

        history = []

        for row in rows:
            history.append({
                "id": row["id"],
                "created_at": row["created_at"],
                "profile": json.loads(row["profile"]),
                "recommendations": json.loads(row["recommendations"])
            })

        return jsonify({
            "success": True,
            "predictions": history
        })

    except Exception:
        app.logger.exception("Could not retrieve prediction history")

        return jsonify({
            "success": False,
            "error": "Could not retrieve prediction history."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
