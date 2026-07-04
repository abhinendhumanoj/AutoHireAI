from app.services.resume_router import select_best_resume

TECH_KEYWORDS = [
    "developer",
    "engineer",
    "python",
    "software",
    "ai",
    "machine learning",
    "data",
    "backend",
    "analyst",
    "cloud",
    "sql"
]

def is_relevant_job(title):

    title = title.lower()

    for keyword in TECH_KEYWORDS:

        if keyword in title:
            return True

    return False


def filter_jobs(jobs):

    filtered_jobs = []

    for job in jobs:

        title = job["title"]

        if is_relevant_job(title):

            result = select_best_resume(title)

            filtered_jobs.append({
                "job_title": title,
                "company": job["company"],
                "apply_link": job["apply_link"],
                "best_resume": result["best_resume"],
                "match_score": result["best_score"]
            })

    return filtered_jobs