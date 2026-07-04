import os

from app.services.resume_matcher import match_resume

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

RESUME_PATHS = {
    "ai_ml": os.path.join(
        BASE_DIR,
        "resumes",
        "ai_ml",
        "ABHINENDHU_MANOJ_RESUME_AI&ML.pdf"
    ),

    "data_analyst": os.path.join(
        BASE_DIR,
        "resumes",
        "data_analyst",
        "ABHINENDHU_MANOJ_RESUME_DA.pdf"
    ),

    "python": os.path.join(
        BASE_DIR,
        "resumes",
        "python",
        "ABHINENDHU_MANOJ_RESUME_PYTHON.pdf"
    ),

    "software_engineer": os.path.join(
        BASE_DIR,
        "resumes",
        "software_engineer",
        "ABHINENDHU_MANOJ_RESUME_SE.pdf"
    ),

    "general": os.path.join(
        BASE_DIR,
        "resumes",
        "general",
        "ABHINENDHU_MANOJ_RESUME.pdf"
    )
}


def select_best_resume(job_description):

    best_resume = None
    best_score = 0
    best_result = None

    for role, path in RESUME_PATHS.items():

        if os.path.exists(path):

            result = match_resume(
                job_description,
                path,
                role
            )

            score = result["match_score"]

            if score > best_score:

                best_score = score
                best_resume = role
                best_result = result

    return {
        "best_resume": best_resume,
        "best_score": best_score,
        "details": best_result
    }