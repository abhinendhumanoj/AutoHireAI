from fastapi import APIRouter

from app.services.job_scraper import scrape_remoteok_jobs
from app.services.job_filter import filter_jobs

router = APIRouter()

@router.get("/filtered-jobs")
def get_filtered_jobs():

    jobs = scrape_remoteok_jobs()

    filtered = filter_jobs(jobs)

    return filtered