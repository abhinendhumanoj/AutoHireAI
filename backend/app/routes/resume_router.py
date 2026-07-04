from fastapi import APIRouter
from app.services.resume_router import select_best_resume

router = APIRouter()

@router.get("/best-resume")
def best_resume_route():

    job_description = """
    Looking for a Python Backend Developer with
    SQL, FastAPI, GitHub and Machine Learning experience
    """

    result = select_best_resume(job_description)

    return result