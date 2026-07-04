from fastapi import APIRouter
from app.services.job_scraper import scrape_remoteok_jobs

router = APIRouter()

@router.get("/jobs")
def get_jobs():

    jobs = scrape_remoteok_jobs()

    return jobs