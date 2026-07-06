from fastapi import APIRouter, UploadFile, File, HTTPException, status
from pathlib import Path
from datetime import datetime
import shutil
import os
import logging

from app.services.resume_parser import parse_resume
from app.services.resume_library import save_resume_metadata

router = APIRouter()

logger = logging.getLogger(__name__)

UPLOAD_DIR = "resumes"
PARSER_VERSION = "4.0"


@router.post(
    "/upload-resume",
    status_code=status.HTTP_201_CREATED
)
async def upload_resume(
    role: str,
    file: UploadFile = File(...)
):
    """
    Upload a resume PDF, parse it,
    generate structured Resume JSON,
    and save it into the resume library.
    """

    # -----------------------------
    # Validate File
    # -----------------------------
    if not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No file selected."
        )

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are allowed."
        )

    # Secure filename
    filename = Path(file.filename).name

    # Create role folder
    role_path = os.path.join(UPLOAD_DIR, role)
    os.makedirs(role_path, exist_ok=True)

    # PDF save location
    file_path = os.path.join(role_path, filename)

    # -----------------------------
    # Save Uploaded PDF
    # -----------------------------
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        logger.info("Resume saved: %s", file_path)

    except Exception as e:
        logger.exception("Failed to save uploaded resume.")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Unable to save uploaded file. {str(e)}"
        )

    # -----------------------------
    # Parse Resume
    # -----------------------------
    try:
        parsed_resume = parse_resume(file_path)

    except Exception as e:
        logger.exception("Resume parsing failed.")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Resume parsing failed. {str(e)}"
        )

    # -----------------------------
    # Add Metadata
    # -----------------------------
    parsed_resume["metadata"] = {
        "parser_version": PARSER_VERSION,
        "parsed_at": datetime.utcnow().isoformat(),
        "source_file": filename
    }

    # -----------------------------
    # Save Resume JSON
    # -----------------------------
    try:
        save_resume_metadata(
            role,
            parsed_resume
        )

        logger.info("Resume JSON saved for role: %s", role)

    except Exception as e:
        logger.exception("Failed to save resume metadata.")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to save resume metadata. {str(e)}"
        )

    # -----------------------------
    # API Response
    # -----------------------------
    return {
        "success": True,
        "message": "Resume uploaded and parsed successfully.",

        "role": role,
        "resume_role": parsed_resume.get("resume_role"),

        "pdf_path": file_path,
        "json_path": f"resume_library/{role}.json",

        "metadata": parsed_resume.get("metadata"),

        "summary": {
            "skills_detected": len(parsed_resume.get("skills", [])),
            "projects_detected": len(parsed_resume.get("projects", [])),
            "experience_entries": len(parsed_resume.get("experience", [])),
            "certifications_detected": len(parsed_resume.get("certifications", []))
        },

        "resume_data": parsed_resume
    }
