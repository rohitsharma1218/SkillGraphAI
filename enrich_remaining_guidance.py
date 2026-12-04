import json
import shutil
from pathlib import Path

path = Path("career_data/career_knowledge.json")
backup = path.with_name("career_knowledge_before_enrichment.json")
shutil.copy2(path, backup)

with path.open(encoding="utf-8") as f:
    data = json.load(f)

def resource(name, url, kind="Official learning resource"):
    return {"name": name, "url": url, "type": kind}

def project(name, level, description):
    return {"name": name, "level": level, "description": description}

def guidance(beginner, intermediate, advanced, resources, projects,
             interview, certifications, progression):
    return {
        "roadmap": [
            {"level": "Beginner", "duration": "1-2 months",
             "topics": beginner},
            {"level": "Intermediate", "duration": "2-3 months",
             "topics": intermediate},
            {"level": "Advanced", "duration": "2-3 months",
             "topics": advanced}
        ],
        "study_materials": resources,
        "projects": projects,
        "interview_preparation": {
            "topics": interview,
            "questions": [
                "Explain the core concepts and tools used in this career.",
                "Describe a practical project you have completed.",
                "How would you debug and solve a real-world problem?",
                "How do you ensure quality, security and reliability?",
                "Explain a technical challenge you faced and how you solved it."
            ]
        },
        "certifications": certifications,
        "career_progression": progression
    }

G = {}

G["AI Engineer"] = guidance(
    ["Python programming", "Linear algebra and statistics", "Machine learning basics", "NumPy and Pandas"],
    ["Scikit-learn", "Deep learning fundamentals", "Neural networks", "NLP and computer vision"],
    ["LLMs and generative AI", "RAG and vector databases", "Model deployment", "AI evaluation and monitoring"],
    [resource("Python", "https://docs.python.org/3/tutorial/"),
     resource("Scikit-learn", "https://scikit-learn.org/stable/user_guide.html"),
     resource("PyTorch Tutorials", "https://pytorch.org/tutorials/"),
     resource("Hugging Face Course", "https://huggingface.co/learn")],
    [project("Spam Classifier", "Beginner", "Train a text classification model."),
     project("Image Recognition App", "Intermediate", "Build and deploy an image classifier."),
     project("RAG Assistant", "Advanced", "Build a document-question-answering AI application.")],
    ["Python", "ML algorithms", "Neural networks", "Transformers", "LLMs", "Model deployment"],
    ["Microsoft Azure AI Fundamentals", "AWS Certified AI Practitioner", "Google Cloud Professional Machine Learning Engineer"],
    ["Junior AI Engineer", "AI Engineer", "Senior AI Engineer", "AI Architect"]
)

G["Automation Engineer"] = guidance(
    ["Python scripting", "Linux basics", "Programming fundamentals", "Git"],
    ["Automation frameworks", "Selenium or Playwright", "API testing", "CI/CD basics"],
    ["Test architecture", "Parallel test execution", "Docker", "Continuous testing"],
    [resource("Python Tutorial", "https://docs.python.org/3/tutorial/"),
     resource("Selenium Documentation", "https://www.selenium.dev/documentation/"),
     resource("Playwright Documentation", "https://playwright.dev/docs/intro"),
     resource("GitHub Actions", "https://docs.github.com/en/actions")],
    [project("File Automation Tool", "Beginner", "Automate file organization and repetitive tasks."),
     project("Web Testing Suite", "Intermediate", "Automate browser testing for a sample website."),
     project("CI Test Pipeline", "Advanced", "Run automated tests through a CI/CD pipeline.")],
    ["Python", "Selenium", "Playwright", "API testing", "CI/CD", "Test design"],
    ["ISTQB Foundation Level", "ISTQB Test Automation Engineer", "Microsoft Azure Fundamentals"],
    ["Automation Tester", "Automation Engineer", "Senior Automation Engineer", "Automation Architect"]
)

G["Business Analyst"] = guidance(
    ["Business fundamentals", "Excel", "Basic statistics", "Communication"],
    ["SQL", "Power BI", "Requirement gathering", "Process modelling"],
    ["Advanced analytics", "Stakeholder management", "Agile and Scrum", "Business strategy"],
    [resource("Microsoft Excel Help", "https://support.microsoft.com/excel"),
     resource("SQLBolt", "https://sqlbolt.com/"),
     resource("Microsoft Power BI Learning", "https://learn.microsoft.com/en-us/training/powerplatform/power-bi/"),
     resource("Atlassian Agile", "https://www.atlassian.com/agile")],
    [project("Sales Analysis", "Beginner", "Analyze sales data and identify business trends."),
     project("Business Dashboard", "Intermediate", "Create a Power BI KPI dashboard."),
     project("Process Improvement Study", "Advanced", "Analyze a workflow and propose measurable improvements.")],
    ["Requirement elicitation", "SQL", "Excel", "Power BI", "Use cases", "Agile"],
    ["ECBA", "Microsoft Power BI Data Analyst Associate", "PMI Professional in Business Analysis"],
    ["Junior Business Analyst", "Business Analyst", "Senior Business Analyst", "Product or Strategy Manager"]
)

G["Cloud Engineer"] = guidance(
    ["Networking fundamentals", "Linux", "Python basics", "Cloud concepts"],
    ["AWS or Azure services", "Virtual machines", "Storage and databases", "Identity and access management"],
    ["Cloud architecture", "Infrastructure as Code", "Containers", "Monitoring and security"],
    [resource("AWS Skill Builder", "https://skillbuilder.aws/"),
     resource("Microsoft Azure Training", "https://learn.microsoft.com/en-us/training/azure/"),
     resource("Google Cloud Training", "https://cloud.google.com/learn/training"),
     resource("Terraform Tutorials", "https://developer.hashicorp.com/terraform/tutorials")],
    [project("Host a Website", "Beginner", "Deploy a static website on a cloud platform."),
     project("Cloud Database App", "Intermediate", "Connect a web application to a managed database."),
     project("Infrastructure Automation", "Advanced", "Provision cloud infrastructure using Terraform.")],
    ["Networking", "IAM", "Cloud storage", "Virtual networks", "Terraform", "High availability"],
    ["AWS Certified Solutions Architect - Associate", "Microsoft Azure Administrator Associate", "Google Associate Cloud Engineer"],
    ["Cloud Support Associate", "Cloud Engineer", "Senior Cloud Engineer", "Cloud Architect"]
)

G["Cybersecurity Analyst"] = guidance(
    ["Networking", "Linux and Windows basics", "Security fundamentals", "Python basics"],
    ["SIEM tools", "Log analysis", "Vulnerability management", "Incident response"],
    ["Threat intelligence", "Security monitoring", "Digital forensics", "Security architecture"],
    [resource("Cisco Skills for All", "https://skillsforall.com/"),
     resource("TryHackMe", "https://tryhackme.com/"),
     resource("OWASP", "https://owasp.org/"),
     resource("MITRE ATT&CK", "https://attack.mitre.org/")],
    [project("Log Analyzer", "Beginner", "Analyze sample system logs for suspicious activity."),
     project("Vulnerability Assessment", "Intermediate", "Assess a deliberately vulnerable lab application."),
     project("Security Monitoring Lab", "Advanced", "Build a home lab to monitor and investigate security events.")],
    ["TCP/IP", "SIEM", "Incident response", "Threat intelligence", "Vulnerability assessment", "Access control"],
    ["CompTIA Security+", "ISC2 Certified in Cybersecurity", "CompTIA CySA+"],
    ["Security Analyst", "Cybersecurity Analyst", "Senior Security Analyst", "Security Consultant"]
)

G["Data Analyst"] = guidance(
    ["Excel", "Statistics", "Data cleaning", "Basic SQL"],
    ["Python", "Pandas", "Data visualization", "Power BI or Tableau"],
    ["Advanced SQL", "Dashboard design", "Business metrics", "Analytical storytelling"],
    [resource("Kaggle Learn", "https://www.kaggle.com/learn"),
     resource("Pandas Documentation", "https://pandas.pydata.org/docs/"),
     resource("SQLBolt", "https://sqlbolt.com/"),
     resource("Microsoft Power BI Learning", "https://learn.microsoft.com/en-us/training/powerplatform/power-bi/")],
    [project("Exploratory Data Analysis", "Beginner", "Clean and explore a public dataset."),
     project("Sales Dashboard", "Intermediate", "Create an interactive dashboard with business KPIs."),
     project("End-to-End Analytics", "Advanced", "Build a complete analysis with SQL, Python and visualizations.")],
    ["SQL joins", "Excel formulas", "Pandas", "Statistics", "Data visualization", "Business KPIs"],
    ["Microsoft Power BI Data Analyst Associate", "Tableau Certified Data Analyst", "Google Data Analytics Certificate"],
    ["Junior Data Analyst", "Data Analyst", "Senior Data Analyst", "Analytics Manager"]
)

G["Data Scientist"] = guidance(
    ["Python", "Statistics and probability", "Linear algebra", "SQL"],
    ["Pandas and NumPy", "Data visualization", "Machine learning", "Feature engineering"],
    ["Model evaluation", "Deep learning basics", "Experimentation", "Model deployment"],
    [resource("Python", "https://docs.python.org/3/tutorial/"),
     resource("Kaggle Learn", "https://www.kaggle.com/learn"),
     resource("Scikit-learn", "https://scikit-learn.org/stable/user_guide.html"),
     resource("StatQuest", "https://statquest.org/")],
    [project("Data Exploration", "Beginner", "Explore a real-world dataset and present insights."),
     project("Prediction Model", "Intermediate", "Train and evaluate a classification or regression model."),
     project("End-to-End ML Project", "Advanced", "Build, deploy and monitor a machine learning application.")],
    ["Probability", "Hypothesis testing", "SQL", "Feature engineering", "Model evaluation", "Overfitting"],
    ["Google Advanced Data Analytics Certificate", "Microsoft Fabric Analytics Engineer Associate", "IBM Data Science Professional Certificate"],
    ["Junior Data Scientist", "Data Scientist", "Senior Data Scientist", "Lead Data Scientist"]
)

G["DevOps Engineer"] = guidance(
    ["Linux", "Networking", "Git and GitHub", "Python or Bash scripting"],
    ["Docker", "CI/CD pipelines", "Cloud fundamentals", "Jenkins or GitHub Actions"],
    ["Kubernetes", "Terraform", "Monitoring and logging", "Infrastructure automation"],
    [resource("Linux Journey", "https://linuxjourney.com/"),
     resource("Docker Get Started", "https://docs.docker.com/get-started/"),
     resource("Kubernetes Basics", "https://kubernetes.io/docs/tutorials/kubernetes-basics/"),
     resource("GitHub Actions", "https://docs.github.com/en/actions")],
    [project("Automated Deployment", "Beginner", "Create a CI pipeline for a sample application."),
     project("Containerized Application", "Intermediate", "Package an application using Docker."),
     project("Kubernetes Deployment", "Advanced", "Deploy and monitor an application on Kubernetes.")],
    ["Linux", "Docker", "Kubernetes", "CI/CD", "Terraform", "Monitoring"],
    ["AWS Certified Cloud Practitioner", "Certified Kubernetes Application Developer", "HashiCorp Terraform Associate"],
    ["DevOps Intern", "DevOps Engineer", "Senior DevOps Engineer", "DevOps Architect"]
)

G["Embedded Systems Engineer"] = guidance(
    ["C and C++", "Digital electronics", "Microcontroller basics", "Computer architecture"],
    ["Arduino or ESP32", "Embedded C", "UART, SPI and I2C", "Sensors and actuators"],
    ["RTOS", "Embedded Linux", "Device drivers", "Power and memory optimization"],
    [resource("Arduino Documentation", "https://docs.arduino.cc/"),
     resource("ESP-IDF Programming Guide", "https://docs.espressif.com/projects/esp-idf/en/stable/"),
     resource("FreeRTOS Documentation", "https://www.freertos.org/Documentation/"),
     resource("Linux Kernel Documentation", "https://docs.kernel.org/")],
    [project("Temperature Monitor", "Beginner", "Read sensor data using a microcontroller."),
     project("Smart Home Controller", "Intermediate", "Control devices using sensors and wireless communication."),
     project("RTOS-Based Device", "Advanced", "Build a multitasking embedded application.")],
    ["C pointers", "Microcontrollers", "Interrupts", "Memory management", "Communication protocols", "RTOS"],
    ["Arm Accredited Engineer", "Certified LabVIEW Associate Developer", "Linux Foundation training certificates"],
    ["Embedded Developer", "Embedded Systems Engineer", "Senior Embedded Engineer", "Embedded Systems Architect"]
)

G["IT Support Engineer"] = guidance(
    ["Computer hardware", "Windows and Linux basics", "Networking fundamentals", "Troubleshooting"],
    ["Operating system administration", "Active Directory basics", "Help desk tools", "System configuration"],
    ["Network troubleshooting", "IT security", "Backup and recovery", "Cloud support"],
    [resource("Microsoft Learn", "https://learn.microsoft.com/en-us/training/"),
     resource("Cisco Skills for All", "https://skillsforall.com/"),
     resource("Ubuntu Documentation", "https://help.ubuntu.com/"),
     resource("CompTIA ITF+ Resources", "https://www.comptia.org/")],
    [project("PC Troubleshooting Guide", "Beginner", "Document common hardware and software fixes."),
     project("Small Office Network", "Intermediate", "Configure a basic network and troubleshoot connectivity."),
     project("IT Help Desk Lab", "Advanced", "Create a ticketing and system-support practice environment.")],
    ["Hardware", "TCP/IP", "DNS and DHCP", "Windows administration", "Linux commands", "Troubleshooting"],
    ["CompTIA A+", "CompTIA Network+", "Microsoft 365 Certified: Fundamentals"],
    ["IT Support Technician", "IT Support Engineer", "Senior Systems Administrator", "IT Operations Manager"]
)

G["Machine Learning Engineer"] = guidance(
    ["Python", "Linear algebra", "Statistics", "NumPy and Pandas"],
    ["Scikit-learn", "Supervised and unsupervised learning", "Feature engineering", "Model evaluation"],
    ["PyTorch or TensorFlow", "MLOps", "Model deployment", "Monitoring and optimization"],
    [resource("Kaggle Learn", "https://www.kaggle.com/learn"),
     resource("Scikit-learn", "https://scikit-learn.org/stable/user_guide.html"),
     resource("PyTorch Tutorials", "https://pytorch.org/tutorials/"),
     resource("Google Machine Learning Crash Course", "https://developers.google.com/machine-learning/crash-course")],
    [project("House Price Predictor", "Beginner", "Train a regression model on housing data."),
     project("Image Classifier", "Intermediate", "Build and evaluate a neural network."),
     project("Deployed ML API", "Advanced", "Serve a trained model through a Flask API.")],
    ["Regression", "Classification", "Bias and variance", "Cross-validation", "Neural networks", "MLOps"],
    ["AWS Certified Machine Learning Engineer - Associate", "Google Professional Machine Learning Engineer", "Microsoft Azure AI Engineer Associate"],
    ["Junior ML Engineer", "Machine Learning Engineer", "Senior ML Engineer", "ML Architect"]
)

G["Penetration Tester"] = guidance(
    ["Networking", "Linux commands", "Python basics", "Web fundamentals"],
    ["Web security", "OWASP Top 10", "Reconnaissance", "Vulnerability assessment"],
    ["Penetration testing methodology", "Reporting and remediation", "Active Directory security", "Advanced web testing"],
    [resource("PortSwigger Web Security Academy", "https://portswigger.net/web-security"),
     resource("OWASP Web Security Testing Guide", "https://owasp.org/www-project-web-security-testing-guide/"),
     resource("TryHackMe", "https://tryhackme.com/"),
     resource("Kali Linux Documentation", "https://www.kali.org/docs/")],
    [project("Web Security Lab", "Beginner", "Practice safely on an intentionally vulnerable local application."),
     project("Vulnerability Report", "Intermediate", "Assess a legal training lab and document findings."),
     project("Full Lab Assessment", "Advanced", "Perform a structured assessment in an authorized lab.")],
    ["OWASP Top 10", "HTTP", "Burp Suite", "Linux", "Common vulnerabilities", "Responsible disclosure"],
    ["CompTIA PenTest+", "OffSec OSCP", "GIAC Penetration Tester"],
    ["Junior Penetration Tester", "Penetration Tester", "Senior Security Consultant", "Red Team Lead"]
)

G["SOC Analyst"] = guidance(
    ["Networking", "Linux and Windows logs", "Security fundamentals", "Basic scripting"],
    ["SIEM platforms", "Log correlation", "Alert triage", "Incident handling"],
    ["Threat hunting", "Detection engineering", "Digital forensics", "MITRE ATT&CK"],
    [resource("Microsoft Security Learning", "https://learn.microsoft.com/en-us/training/security/"),
     resource("MITRE ATT&CK", "https://attack.mitre.org/"),
     resource("CyberDefenders", "https://cyberdefenders.org/"),
     resource("Splunk Education", "https://www.splunk.com/en_us/training.html")],
    [project("Windows Log Investigation", "Beginner", "Investigate sample Windows event logs."),
     project("SIEM Alert Dashboard", "Intermediate", "Build dashboards and rules using sample security logs."),
     project("Threat Hunting Exercise", "Advanced", "Investigate a simulated incident using a security lab.")],
    ["SIEM", "Log analysis", "Incident response", "MITRE ATT&CK", "IOC analysis", "Threat hunting"],
    ["CompTIA Security+", "CompTIA CySA+", "Microsoft Security Operations Analyst Associate"],
    ["SOC Analyst L1", "SOC Analyst L2", "Senior SOC Analyst", "SOC Manager"]
)

updated = 0
missing = []

for career in data["careers"]:
    name = career.get("name")
    if name in G and not career.get("career_guidance"):
        career["career_guidance"] = G[name]
        updated += 1
    if name in G and not career.get("career_guidance"):
        missing.append(name)

with path.open("w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("Guidance added:", updated)
print("Existing guidance preserved.")
print("Backup saved:", backup)
print("Still missing:", missing or "None")
