
import json
from pathlib import Path

FILE = Path("career_data/career_knowledge.json")

GUIDANCE = {
    "Full Stack Developer": {
        "roadmap": [
            {"level": "Beginner", "duration": "1-2 months", "topics": ["HTML", "CSS", "Responsive Design", "JavaScript fundamentals", "Git and GitHub"]},
            {"level": "Intermediate", "duration": "2-3 months", "topics": ["JavaScript DOM", "Python", "Django or Flask", "SQL", "REST APIs", "Authentication"]},
            {"level": "Advanced", "duration": "2-3 months", "topics": ["PostgreSQL", "Testing", "Web Security", "Deployment", "Performance Optimization", "System Design"]}
        ],
        "study_materials": [
            {"name": "MDN Web Development", "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development", "type": "Free course"},
            {"name": "The Odin Project", "url": "https://www.theodinproject.com/", "type": "Free full-stack curriculum"},
            {"name": "Django Official Tutorial", "url": "https://www.djangoproject.com/start/", "type": "Official documentation"},
            {"name": "Flask Tutorial", "url": "https://flask.palletsprojects.com/en/stable/tutorial/", "type": "Official documentation"},
            {"name": "PostgreSQL Tutorial", "url": "https://www.postgresql.org/docs/current/tutorial.html", "type": "Official documentation"},
            {"name": "Git Documentation", "url": "https://git-scm.com/doc", "type": "Official documentation"}
        ],
        "projects": [
            {"name": "Personal Portfolio", "level": "Beginner", "description": "Build a responsive portfolio with projects and contact information."},
            {"name": "E-commerce Platform", "level": "Intermediate", "description": "Build product listings, cart, authentication and order management."},
            {"name": "Learning Management System", "level": "Advanced", "description": "Build student accounts, courses, quizzes, progress tracking and admin dashboard."}
        ],
        "interview_preparation": {
            "topics": ["HTML semantics", "CSS Flexbox and Grid", "JavaScript closures and promises", "Python OOP", "Django architecture", "REST APIs", "SQL joins", "Authentication", "HTTP methods", "Deployment"],
            "questions": [
                "What happens when you enter a URL in a browser?",
                "What is the difference between frontend and backend?",
                "Explain the MVC and MVT architectures.",
                "What is REST API?",
                "What is the difference between GET and POST?",
                "Explain SQL joins.",
                "How does authentication work in a web application?",
                "What is the difference between session and token authentication?"
            ]
        },
        "certifications": [
            {"name": "freeCodeCamp Responsive Web Design", "url": "https://www.freecodecamp.org/learn/"},
            {"name": "Meta Front-End Developer Certificate", "url": "https://www.coursera.org/professional-certificates/meta-front-end-developer"}
        ],
        "career_progression": ["Junior Web Developer", "Full Stack Developer", "Senior Full Stack Developer", "Technical Lead", "Software Architect"]
    },

    "Backend Developer": {
        "roadmap": [
            {"level": "Beginner", "duration": "1-2 months", "topics": ["Python", "Java or another backend language", "OOP", "Data Structures", "Git", "SQL fundamentals"]},
            {"level": "Intermediate", "duration": "2-3 months", "topics": ["Django or Flask", "REST APIs", "PostgreSQL", "Authentication", "ORM", "API Testing"]},
            {"level": "Advanced", "duration": "2-3 months", "topics": ["Caching", "Redis", "Docker", "Cloud Deployment", "Security", "Scalability", "System Design"]}
        ],
        "study_materials": [
            {"name": "Python Tutorial", "url": "https://docs.python.org/3/tutorial/", "type": "Official documentation"},
            {"name": "Django Official Tutorial", "url": "https://www.djangoproject.com/start/", "type": "Official documentation"},
            {"name": "Flask Tutorial", "url": "https://flask.palletsprojects.com/en/stable/tutorial/", "type": "Official documentation"},
            {"name": "PostgreSQL Tutorial", "url": "https://www.postgresql.org/docs/current/tutorial.html", "type": "Official documentation"},
            {"name": "REST API Concepts", "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview", "type": "Free learning guide"},
            {"name": "OWASP Top 10", "url": "https://owasp.org/www-project-top-ten/", "type": "Security resource"}
        ],
        "projects": [
            {"name": "Task Management API", "level": "Beginner", "description": "Create CRUD APIs with database storage."},
            {"name": "Authentication System", "level": "Intermediate", "description": "Build registration, login, password reset and role-based access."},
            {"name": "Scalable E-commerce Backend", "level": "Advanced", "description": "Build product, payment integration, order and inventory APIs."}
        ],
        "interview_preparation": {
            "topics": ["OOP", "Data Structures", "SQL", "Database Indexing", "REST APIs", "HTTP", "Authentication", "Caching", "Concurrency", "System Design"],
            "questions": [
                "What happens when an API request reaches a server?",
                "What is the difference between SQL and NoSQL?",
                "What is database indexing?",
                "Explain database normalization.",
                "What is middleware?",
                "What is authentication versus authorization?",
                "How would you design a URL-shortening service?",
                "How do you improve API performance?"
            ]
        },
        "certifications": [
            {"name": "HackerRank Python Skills", "url": "https://www.hackerrank.com/skills-verification"},
            {"name": "AWS Certified Developer", "url": "https://aws.amazon.com/certification/certified-developer-associate/"}
        ],
        "career_progression": ["Junior Backend Developer", "Backend Developer", "Senior Backend Developer", "Backend Architect", "Engineering Lead"]
    },

    "Software Engineer": {
        "roadmap": [
            {"level": "Beginner", "duration": "2 months", "topics": ["Java or Python", "Programming fundamentals", "OOP", "Git", "Basic SQL"]},
            {"level": "Intermediate", "duration": "2-3 months", "topics": ["Data Structures", "Algorithms", "DBMS", "Operating Systems", "Computer Networks", "Software Testing"]},
            {"level": "Advanced", "duration": "3 months", "topics": ["System Design", "Design Patterns", "Clean Code", "Distributed Systems", "Cloud Fundamentals", "Scalable Applications"]}
        ],
        "study_materials": [
            {"name": "CS50 Introduction to Computer Science", "url": "https://cs50.harvard.edu/x/", "type": "Free university course"},
            {"name": "Java Documentation", "url": "https://dev.java/learn/", "type": "Official learning resource"},
            {"name": "Python Tutorial", "url": "https://docs.python.org/3/tutorial/", "type": "Official documentation"},
            {"name": "Git Documentation", "url": "https://git-scm.com/doc", "type": "Official documentation"},
            {"name": "LeetCode Practice", "url": "https://leetcode.com/problemset/", "type": "Coding practice"},
            {"name": "roadmap.sh", "url": "https://roadmap.sh/software-design-architecture", "type": "Learning roadmap"}
        ],
        "projects": [
            {"name": "Student Management System", "level": "Beginner", "description": "Build a CRUD application using OOP and a database."},
            {"name": "Expense Tracker", "level": "Intermediate", "description": "Build an application with authentication, reports and data visualization."},
            {"name": "Real-time Collaboration Platform", "level": "Advanced", "description": "Build a multi-user application with APIs, database and real-time updates."}
        ],
        "interview_preparation": {
            "topics": ["Arrays", "Strings", "Linked Lists", "Stacks", "Queues", "Trees", "Graphs", "Dynamic Programming", "OOP", "DBMS", "OS", "Computer Networks", "System Design"],
            "questions": [
                "Explain the four pillars of OOP.",
                "What is the difference between an array and a linked list?",
                "Explain stack and queue.",
                "What is time complexity?",
                "What is a process versus a thread?",
                "Explain deadlock.",
                "What is database normalization?",
                "Explain the OSI model.",
                "What is the difference between REST and GraphQL?",
                "How would you design a URL-shortening system?"
            ]
        },
        "certifications": [
            {"name": "HackerRank Problem Solving", "url": "https://www.hackerrank.com/skills-verification"},
            {"name": "Oracle Java Certification", "url": "https://education.oracle.com/java"}
        ],
        "career_progression": ["Junior Software Engineer", "Software Engineer", "Senior Software Engineer", "Staff Engineer", "Principal Engineer"]
    }
}


def main():
    with FILE.open("r", encoding="utf-8") as f:
        data = json.load(f)

    updated = []

    for career in data["careers"]:
        name = career.get("name")

        if name in GUIDANCE:
            career["career_guidance"] = GUIDANCE[name]
            updated.append(name)

    with FILE.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print("Career guidance added successfully!")
    print("Updated careers:", sorted(set(updated)))


if __name__ == "__main__":
    main()
