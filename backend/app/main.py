from fastapi import FastAPI

from app.routes.upload import router as upload_router
from app.routes.parse_resume import router as parser_router
from app.routes.match import router as matcher_router
from app.routes.resume_router import router as resume_router
from app.routes.resumes import router as resumes_crud_router   # NEW
from app.routes.jobs import router as jobs_router
from app.routes.filter_jobs import router as filter_router
from app.routes.apply import router as apply_router
from app.routes.resumes import router as resumes_crud_router
from app.routes.job_management import router as job_management_router

app = FastAPI()

app.include_router(job_management_router)
app.include_router(upload_router)
app.include_router(parser_router)
app.include_router(matcher_router)
app.include_router(resume_router)
app.include_router(resumes_crud_router)   # NEW
app.include_router(jobs_router)
app.include_router(filter_router)
app.include_router(apply_router)
app.include_router(resumes_crud_router)


@app.get("/")
def home():
    return {
        "message": "AutoHire AI Backend Running"
    }