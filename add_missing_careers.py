
import json
from pathlib import Path

FILE = Path("career_data/career_knowledge.json")

with open(FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

new_careers = [
    {
        "name": "AI Engineer",
        "category": "AI/ML",
        "description": "Develops AI-powered applications and intelligent systems using machine learning and generative AI.",
        "technical_skills": ["Python", "Artificial Intelligence", "Machine Learning", "NLP", "LLM", "TensorFlow", "PyTorch", "Generative AI"],
        "soft_skills": ["Problem Solving", "Analytical Thinking", "Research"],
        "qualifications": ["B.Tech", "B.E.", "B.Sc", "M.Tech", "M.Sc"],
        "recommended_learning": ["Python and Machine Learning", "Deep Learning", "Natural Language Processing", "Large Language Models", "Build AI-powered applications"]
    },
    {
        "name": "Automation Engineer",
        "category": "Software Development",
        "description": "Builds automated testing and workflow systems to improve software quality and operational efficiency.",
        "technical_skills": ["Python", "Java", "Selenium", "Automation Testing", "Software Testing", "CI/CD", "Agile"],
        "soft_skills": ["Attention to Detail", "Problem Solving", "Communication"],
        "qualifications": ["B.Tech", "B.E.", "B.Sc", "MCA"],
        "recommended_learning": ["Programming Fundamentals", "Software Testing", "Selenium Automation", "Automation Frameworks", "CI/CD Pipelines"]
    },
    {
        "name": "Cloud Engineer",
        "category": "Cloud Computing",
        "description": "Designs, deploys and maintains cloud infrastructure and services.",
        "technical_skills": ["AWS", "Microsoft Azure", "GCP", "Linux", "Networking", "Docker", "Kubernetes", "Terraform", "Python"],
        "soft_skills": ["Problem Solving", "Troubleshooting", "Communication"],
        "qualifications": ["B.Tech", "B.E.", "B.Sc", "MCA"],
        "recommended_learning": ["Linux and Networking", "Cloud Fundamentals", "AWS or Azure", "Docker and Kubernetes", "Terraform and Infrastructure as Code"]
    },
    {
        "name": "DevOps Engineer",
        "category": "Cloud Computing",
        "description": "Automates software delivery, deployment and infrastructure management.",
        "technical_skills": ["Linux", "Docker", "Kubernetes", "AWS", "GCP", "Terraform", "Jenkins", "Python", "CI/CD", "Git"],
        "soft_skills": ["Collaboration", "Problem Solving", "Analytical Thinking"],
        "qualifications": ["B.Tech", "B.E.", "B.Sc", "MCA"],
        "recommended_learning": ["Linux and Git", "Shell Scripting and Python", "Docker", "Kubernetes", "Jenkins and CI/CD", "Cloud Platforms"]
    },
    {
        "name": "Embedded Systems Engineer",
        "category": "Embedded Systems",
        "description": "Develops software for embedded devices, microcontrollers and hardware-based systems.",
        "technical_skills": ["C", "C++", "Embedded C", "Microcontrollers", "RTOS", "UART", "I2C", "SPI", "Linux"],
        "soft_skills": ["Analytical Thinking", "Debugging", "Attention to Detail"],
        "qualifications": ["B.Tech", "B.E.", "Electronics Engineering", "M.Tech"],
        "recommended_learning": ["C and C++ Programming", "Digital Electronics", "Microcontrollers", "Embedded C", "Communication Protocols", "RTOS"]
    },
    {
        "name": "IT Support Engineer",
        "category": "IT Support",
        "description": "Maintains computer systems, troubleshoots technical issues and supports users and IT infrastructure.",
        "technical_skills": ["Troubleshooting", "Networking", "Linux", "Windows", "Desktop Support", "Hardware Support", "IT Helpdesk"],
        "soft_skills": ["Communication", "Patience", "Problem Solving"],
        "qualifications": ["B.Tech", "B.E.", "BCA", "B.Sc", "Diploma"],
        "recommended_learning": ["Computer Hardware Fundamentals", "Operating Systems", "Networking Basics", "Linux and Windows Administration", "IT Support Tools"]
    },
    {
        "name": "Penetration Tester",
        "category": "Cybersecurity",
        "description": "Tests applications and systems for security vulnerabilities through authorized security assessments.",
        "technical_skills": ["Networking", "Linux", "Python", "Penetration Testing", "Burp Suite", "OWASP", "Web Application Security", "API Security"],
        "soft_skills": ["Analytical Thinking", "Ethical Judgment", "Problem Solving"],
        "qualifications": ["B.Tech", "B.E.", "BCA", "B.Sc", "MCA"],
        "recommended_learning": ["Networking and Linux", "Web Security Fundamentals", "OWASP Top 10", "Burp Suite", "Practice in Authorized Security Labs"]
    },
    {
        "name": "SOC Analyst",
        "category": "Cybersecurity",
        "description": "Monitors security alerts, investigates threats and helps protect organizational systems.",
        "technical_skills": ["Networking", "Linux", "SIEM", "Splunk", "Microsoft Sentinel", "Incident Response", "Threat Intelligence", "Log Analysis"],
        "soft_skills": ["Attention to Detail", "Analytical Thinking", "Communication"],
        "qualifications": ["B.Tech", "B.E.", "BCA", "B.Sc", "MCA"],
        "recommended_learning": ["Networking Fundamentals", "Linux", "Cybersecurity Fundamentals", "SIEM Tools", "Log Analysis", "Incident Response"]
    }
]

existing = {
    career["name"].strip().lower()
    for career in data["careers"]
    if isinstance(career, dict) and "name" in career
}

added = 0

for career in new_careers:
    if career["name"].strip().lower() not in existing:
        data["careers"].append(career)
        existing.add(career["name"].strip().lower())
        added += 1

with open(FILE, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print(f"Added {added} new career profiles.")
print(f"Total career profiles: {len(data['careers'])}")
