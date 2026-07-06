from datetime import datetime

from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text

from app.database.database import Base


# =====================================================
# Resume Model
# =====================================================

class Resume(Base):

    __tablename__ = "resumes"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    role = Column(
        String(100),
        nullable=False
    )

    resume_name = Column(
        String(255),
        nullable=False
    )

    json_path = Column(
        String(255),
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )


# =====================================================
# Job Model
# =====================================================

class Job(Base):

    __tablename__ = "jobs"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    title = Column(
        String(255),
        nullable=False
    )

    company = Column(
        String(255),
        nullable=False
    )

    location = Column(
        String(255)
    )

    experience = Column(
        String(100)
    )

    salary = Column(
        String(100)
    )

    skills = Column(
        Text
    )

    description = Column(
        Text
    )

    source = Column(
        String(100)
    )

    url = Column(
        String(500),
        unique=True
    )

    posted_date = Column(
        String(100)
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )


# =====================================================
# Application Model
# =====================================================

class Application(Base):

    __tablename__ = "applications"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    resume_id = Column(
        Integer,
        nullable=False
    )

    job_id = Column(
        Integer,
        nullable=False
    )

    status = Column(
        String(100),
        default="Pending"
    )

    cover_letter_path = Column(
        String(255)
    )

    notes = Column(
        Text
    )

    applied_at = Column(
        DateTime,
        default=datetime.utcnow
    )