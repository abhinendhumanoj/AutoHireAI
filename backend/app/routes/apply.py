from fastapi import APIRouter

from app.services.job_scraper import scrape_remoteok_jobs
from app.services.job_filter import filter_jobs
from app.services.auto_apply import auto_apply_job

router = APIRouter()

@router.get("/auto-apply")
def auto_apply():

    jobs = scrape_remoteok_jobs()

    filtered_jobs = filter_jobs(jobs)

    applied_jobs = []

    for job in filtered_jobs[:3]:

        result = auto_apply_job(job)

        applied_jobs.append(result)

    return applied_jobs