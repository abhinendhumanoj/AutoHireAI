from sqlalchemy.orm import Session

from app.database import models, schemas


# =====================================================
# Resume CRUD
# =====================================================

def create_resume(db: Session, resume: schemas.ResumeCreate):
    """Create a new resume."""

    db_resume = models.Resume(
        role=resume.role,
        resume_name=resume.resume_name,
        json_path=resume.json_path
    )

    db.add(db_resume)
    db.commit()
    db.refresh(db_resume)

    return db_resume


def get_resume(db: Session, resume_id: int):
    """Get a resume by ID."""

    return (
        db.query(models.Resume)
        .filter(models.Resume.id == resume_id)
        .first()
    )


def get_all_resumes(db: Session):
    """Get all resumes."""

    return db.query(models.Resume).all()


def delete_resume(db: Session, resume_id: int):
    """Delete a resume."""

    resume = (
        db.query(models.Resume)
        .filter(models.Resume.id == resume_id)
        .first()
    )

    if resume is None:
        return None

    db.delete(resume)
    db.commit()

    return resume


# =====================================================
# Job CRUD
# =====================================================

def create_job(db: Session, job: schemas.JobCreate):
    """Create a new job."""

    db_job = models.Job(
        title=job.title,
        company=job.company,
        location=job.location,
        experience=job.experience,
        salary=job.salary,
        skills=job.skills,
        description=job.description,
        source=job.source,
        url=job.url,
        posted_date=job.posted_date
    )

    db.add(db_job)
    db.commit()
    db.refresh(db_job)

    return db_job


def get_job(db: Session, job_id: int):
    """Get a job by ID."""

    return (
        db.query(models.Job)
        .filter(models.Job.id == job_id)
        .first()
    )


def get_all_jobs(db: Session):
    """Get all jobs."""

    return db.query(models.Job).all()


def delete_job(db: Session, job_id: int):
    """Delete a job."""

    job = (
        db.query(models.Job)
        .filter(models.Job.id == job_id)
        .first()
    )

    if job is None:
        return None

    db.delete(job)
    db.commit()

    return job