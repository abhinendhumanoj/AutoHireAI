from app.services.resume_parser import parse_resume

ROLE_KEYWORDS = {

    "python": [
        "python",
        "backend",
        "fastapi",
        "django",
        "flask"
    ],

    "software_engineer": [
        "software",
        "engineer",
        "developer",
        "c++",
        "java",
        "api"
    ],

    "data_analyst": [
        "data",
        "analyst",
        "power bi",
        "sql",
        "excel"
    ],

    "ai_ml": [
        "ai",
        "machine learning",
        "deep learning",
        "nlp"
    ]
}


def calculate_match(job_description, role):

    job_description = job_description.lower()

    matched_keywords = []

    role_keywords = ROLE_KEYWORDS.get(role, [])

    for keyword in role_keywords:

        if keyword.lower() in job_description:
            matched_keywords.append(keyword)

    score = len(matched_keywords) * 20

    return score, matched_keywords


def match_resume(job_description, pdf_path, role):

    parsed_data = parse_resume(pdf_path)

    score, matched_keywords = calculate_match(
        job_description,
        role
    )

    return {
        "match_score": score,
        "matched_keywords": matched_keywords,
        "resume_data": parsed_data
    }