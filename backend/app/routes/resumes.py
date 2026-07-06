from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import crud
from app.database.database import get_db

router = APIRouter(
    prefix="/resumes",
    tags=["Resumes"]
)


# =====================================================
# Get All Resumes
# =====================================================
@router.get("/")
def get_all_resumes(
    db: Session = Depends(get_db)
):
    resumes = crud.get_all_resumes(db)

    return {
        "count": len(resumes),
        "resumes": resumes
    }


# =====================================================
# Get Resume By ID
# =====================================================
@router.get("/{resume_id}")
def get_resume(
    resume_id: int,
    db: Session = Depends(get_db)
):
    resume = crud.get_resume(db, resume_id)

    if resume is None:
        raise HTTPException(
            status_code=404,
            detail="Resume not found."
        )

    return resume


# =====================================================
# Delete Resume
# =====================================================
@router.delete("/{resume_id}")
def delete_resume(
    resume_id: int,
    db: Session = Depends(get_db)
):
    resume = crud.delete_resume(db, resume_id)

    if resume is None:
        raise HTTPException(
            status_code=404,
            detail="Resume not found."
        )

    return {
        "message": "Resume deleted successfully.",
        "resume_id": resume_id
    }