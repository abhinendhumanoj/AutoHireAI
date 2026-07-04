from fastapi import APIRouter, UploadFile, File
import shutil
import os

router = APIRouter()

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

UPLOAD_DIR = os.path.join(BASE_DIR, "resumes")


@router.post("/upload-resume")
async def upload_resume(
    role: str,
    file: UploadFile = File(...)
):

    role_path = os.path.join(
        UPLOAD_DIR,
        role
    )

    os.makedirs(
        role_path,
        exist_ok=True
    )

    # Delete old resume(s)

    for old_file in os.listdir(role_path):

        old_path = os.path.join(
            role_path,
            old_file
        )

        if os.path.isfile(old_path):
            os.remove(old_path)

    # Save new resume

    file_path = os.path.join(
        role_path,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    return {

        "message": "Resume Updated Successfully",

        "role": role,

        "saved_as": file.filename,

        "path": file_path

    }