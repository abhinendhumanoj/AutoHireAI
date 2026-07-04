from fastapi import APIRouter
from app.services.resume_matcher import match_resume

router = APIRouter()

@router.get("/match-resume")
def match_resume_route():

    job_description = """
    Looking for a Python Developer with SQL, FastAPI,
    Machine Learning, Pandas and GitHub experience
    """

    pdf_path = "resumes/python/ABHINENDHU_MANOJ_RESUME_PYTHON.pdf"

    role = "python"

    result = match_resume(
        job_description,
        pdf_path,
        role
    )

    return result