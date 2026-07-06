# CRUD operations will be added herefrom sqlalchemy.orm import Session

from sqlalchemy.orm import Session

from app.database import models, schemas

# =====================================================
# Resume CRUD
# =====================================================

def create_resume(db: Session, resume: schemas.ResumeCreate):
    """
    Create a new resume record.
    """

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
    """
    Get a resume by ID.
    """

    return (
        db.query(models.Resume)
        .filter(models.Resume.id == resume_id)
        .first()
    )


def get_all_resumes(db: Session):
    """
    Get all resumes.
    """

    return db.query(models.Resume).all()


def delete_resume(db: Session, resume_id: int):
    """
    Delete a resume.
    """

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