"""
AutoHireAI - resume_parser.py (V5 Skeleton)

NOTE:
This file is a cleaned template based on your current parser.
It preserves your working architecture while removing duplicate
sections and providing placeholders for future improvements.
"""

import fitz
import re

from app.config.skills import SKILLS
from app.config.technologies import TECHNOLOGIES
from app.config.certification_keywords import CERTIFICATION_KEYWORDS
from app.config.role_keywords import ROLE_KEYWORDS


def extract_text_from_pdf(pdf_path):
    text = ""
    doc = fitz.open(pdf_path)
    for page in doc:
        text += page.get_text()
    doc.close()
    return text


def extract_name(text):
    for line in text.split("\n")[:10]:
        line = line.strip()
        if len(line) > 3 and "@" not in line and "resume" not in line.lower() and "phone" not in line.lower():
            return line
    return None


def extract_email(text):
    m = re.search(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text.replace("\u200b",""))
    return m.group(0) if m else None


def extract_phone(text):
    m = re.search(r"\+?\d[\d -]{8,12}\d", text)
    return m.group(0) if m else None


def extract_links(text):
    github = linkedin = portfolio = None
    for url in re.findall(r"https?://[^\s]+", text):
        low = url.lower()
        if "github.com" in low:
            github = url
        elif "linkedin.com" in low:
            linkedin = url
        else:
            portfolio = url
    return {
        "github": github,
        "linkedin": linkedin,
        "portfolio": portfolio
    }


def extract_skills(text):
    t = text.lower()
    return sorted({s for s in SKILLS if s.lower() in t})


def extract_technologies(text):
    t = text.lower()
    return sorted({x for x in TECHNOLOGIES if x.lower() in t})


def extract_projects(text):
    lines = text.split("\n")
    projects = []
    capture = False
    current = None

    stop = {
        "education","experience","technical skills","skills",
        "certifications","publications","achievements",
        "languages","interests","contact"
    }

    for line in lines:
        clean = line.strip()
        if not clean:
            continue

        low = clean.lower()

        if low == "projects":
            capture = True
            continue

        if not capture:
            continue

        if low in stop:
            break

        if clean.startswith(("•","-")):
            if current:
                current["description"].append(clean.lstrip("•- ").strip())
            continue

        if current:
            projects.append(current)

        current = {
            "title": clean,
            "description": [],
            "skills_used": []
        }

    if current:
        projects.append(current)

    for project in projects:
        desc = " ".join(project["description"]).lower()
        found = []
        for tech in TECHNOLOGIES:
            pattern = r"\b" + re.escape(tech.lower()) + r"\b"
            if re.search(pattern, desc):
                found.append(tech)
        project["skills_used"] = sorted(set(found))

    return projects


def extract_section(text, headings):
    lines = text.split("\n")
    result = []
    capture = False

    stop = {
        "education","experience","projects","skills",
        "technical skills","certifications","publications",
        "achievements","languages","interests","contact"
    }

    for line in lines:
        clean = line.strip()
        if not clean:
            continue

        low = clean.lower()

        if any(low == h.lower() for h in headings):
            capture = True
            continue

        if capture:
            if low in stop:
                break
            result.append(clean)

    return result


def extract_education(text):
    return extract_section(text, ["Education","Academic","Qualification"])


def extract_experience(text):
    # Keep your latest structured version here
    return extract_section(text, ["Experience","Work Experience","Internship"])


def extract_certifications(text):
    certs = extract_section(text, ["Certifications","Certification","Courses"])
    for line in text.split("\n"):
        for kw in CERTIFICATION_KEYWORDS:
            if kw.lower() in line.lower():
                s = line.strip()
                if s and s not in certs:
                    certs.append(s)
    return sorted(set(certs))


def detect_resume_role(text):
    lower = text.lower()
    scores = {}
    for role, keywords in ROLE_KEYWORDS.items():
        score = 0
        for kw, weight in keywords.items():
            if kw.lower() in lower:
                score += weight
        scores[role] = score
    return max(scores, key=scores.get), scores


def parse_resume(pdf_path):
    text = extract_text_from_pdf(pdf_path)
    links = extract_links(text)
    role, scores = detect_resume_role(text)

    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "github": links["github"],
        "linkedin": links["linkedin"],
        "portfolio": links["portfolio"],
        "resume_role": role,
        "role_scores": scores,
        "skills": extract_skills(text),
        "technologies": extract_technologies(text),
        "projects": extract_projects(text),
        "education": extract_education(text),
        "experience": extract_experience(text),
        "certifications": extract_certifications(text),
    }
