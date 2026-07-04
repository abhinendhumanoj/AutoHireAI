import fitz
import re

def extract_text_from_pdf(pdf_path):

    text = ""

    doc = fitz.open(pdf_path)

    for page in doc:
        text += page.get_text()

    return text


def extract_email(text):

    # Remove invisible unicode characters
    cleaned_text = text.replace("\u200b", "")

    email_pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'

    match = re.search(email_pattern, cleaned_text)

    if match:
        return match.group(0)

    return None


def extract_phone(text):

    match = re.search(r'\+?\d[\d -]{8,12}\d', text)

    if match:
        return match.group(0)

    return None


def extract_skills(text):

    skills_list = [
        "Python",
        "SQL",
        "Power BI",
        "Machine Learning",
        "Pandas",
        "NumPy",
        "ReactJS",
        "Node.js",
        "HTML",
        "CSS",
        "FastAPI",
        "MySQL",
        "GitHub"
    ]

    found_skills = []

    for skill in skills_list:

        if skill.lower() in text.lower():
            found_skills.append(skill)

    return found_skills


def parse_resume(pdf_path):

    text = extract_text_from_pdf(pdf_path)

    print(text)

    data = {
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text)
    }

    return data