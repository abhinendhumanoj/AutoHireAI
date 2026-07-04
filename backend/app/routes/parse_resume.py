from fastapi import APIRouter
from app.services.resume_parser import parse_resume

router = APIRouter()

@router.get("/parse-resume")
def parse_resume_route():

    pdf_path = "resumes/ai_ml/ABHINENDHU_MANOJ_RESUME_AI&ML.pdf"

    data = parse_resume(pdf_path)

    return data