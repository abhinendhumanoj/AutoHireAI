# Pydantic schemas will be added herefrom datetime import datetime

from datetime import datetime
from pydantic import BaseModel, ConfigDict


# =====================================================
# Resume Schemas
# =====================================================

class ResumeBase(BaseModel):
    role: str
    resume_name: str
    json_path: str


class ResumeCreate(ResumeBase):
    pass


class ResumeResponse(ResumeBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# =====================================================
# Job Schemas
# =====================================================

class JobBase(BaseModel):
    title: str
    company: str
    location: str | None = None
    experience: str | None = None
    salary: str | None = None
    skills: str | None = None
    description: str | None = None
    source: str | None = None
    url: str | None = None
    posted_date: str | None = None


class JobCreate(JobBase):
    pass


class JobResponse(JobBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# =====================================================
# Application Schemas
# =====================================================

class ApplicationBase(BaseModel):
    resume_id: int
    job_id: int
    status: str = "Pending"
    cover_letter_path: str | None = None
    notes: str | None = None


class ApplicationCreate(ApplicationBase):
    pass


class ApplicationResponse(ApplicationBase):
    id: int
    applied_at: datetime

    model_config = ConfigDict(from_attributes=True)