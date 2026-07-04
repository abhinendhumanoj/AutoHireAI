import fitz
import re


# -----------------------------
# Extract Full Text
# -----------------------------

def extract_text_from_pdf(pdf_path):

    text = ""

    doc = fitz.open(pdf_path)

    for page in doc:
        text += page.get_text()

    return text


# -----------------------------
# Email
# -----------------------------

def extract_email(text):

    cleaned_text = text.replace("\u200b", "")

    email_pattern = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"

    match = re.search(email_pattern, cleaned_text)

    if match:
        return match.group(0)

    return None


# -----------------------------
# Phone
# -----------------------------

def extract_phone(text):

    match = re.search(r"\+?\d[\d -]{8,12}\d", text)

    if match:
        return match.group(0)

    return None


# -----------------------------
# Skills
# -----------------------------

def extract_skills(text):

    skills_list = [

        "Python",
        "SQL",
        "Power BI",
        "Machine Learning",
        "Deep Learning",
        "Artificial Intelligence",
        "Generative AI",
        "Pandas",
        "NumPy",
        "Scikit-Learn",
        "TensorFlow",
        "PyTorch",
        "ReactJS",
        "Node.js",
        "FastAPI",
        "HTML",
        "CSS",
        "JavaScript",
        "MySQL",
        "Git",
        "GitHub",
        "Tableau",
        "Excel"

    ]

    found_skills = []

    for skill in skills_list:

        if skill.lower() in text.lower():

            found_skills.append(skill)

    return found_skills


# -----------------------------
# Projects
# -----------------------------

def extract_projects(text):

    project_keywords = [

        "Project",

        "Projects",

        "Personalized Learning",

        "Online Voting",

        "Weather",

        "Resume",

        "Portfolio",

        "Chatbot",

        "Prediction",

        "Analysis",

        "Dashboard",

        "Management",

        "Automation"

    ]

    projects = []

    lines = text.split("\n")

    for line in lines:

        for keyword in project_keywords:

            if keyword.lower() in line.lower():

                line = line.strip()

                if line not in projects:

                    projects.append(line)

    return projects


# -----------------------------
# Resume Parser
# -----------------------------

def parse_resume(pdf_path):

    text = extract_text_from_pdf(pdf_path)

    data = {

        "email": extract_email(text),

        "phone": extract_phone(text),

        "skills": extract_skills(text),

        "projects": extract_projects(text)

    }

    return data