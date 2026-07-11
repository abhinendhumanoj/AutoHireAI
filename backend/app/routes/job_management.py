from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import crud, schemas
from app.database.database import get_db

router = APIRouter(
    prefix="/job-management",
    tags=["Job Management"]
)


# =====================================================
# Create Job
# =====================================================

@router.post("/")
def create_job(
    job: schemas.JobCreate,
    db: Session = Depends(get_db)
):
    db_job = crud.create_job(db, job)

    return {
        "success": True,
        "message": "Job created successfully.",
        "job": db_job
    }


# =====================================================
# Get All Jobs
# =====================================================

@router.get("/")
def get_all_jobs(
    db: Session = Depends(get_db)
):
    jobs = crud.get_all_jobs(db)

    return {
        "count": len(jobs),
        "jobs": jobs
    }


# =====================================================
# Get Job By ID
# =====================================================

@router.get("/{job_id}")
def get_job(
    job_id: int,
    db: Session = Depends(get_db)
):
    job = crud.get_job(db, job_id)

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found."
        )

    return job


# =====================================================
# Delete Job
# =====================================================

@router.delete("/{job_id}")
def delete_job(
    job_id: int,
    db: Session = Depends(get_db)
):
    job = crud.delete_job(db, job_id)

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found."
        )

    return {
        "success": True,
        "message": "Job deleted successfully.",
        "job_id": job_id
    }