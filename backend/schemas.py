
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class VacancyCreate(BaseModel):
    vacancy_code: str = Field(min_length=2, max_length=30)
    job_title: str
    company_name: str
    official_status: str = "UNKNOWN"
    source_name: str = "Employer-provided"
    source_url: Optional[str] = None


class VacancyStatusUpdate(BaseModel):
    official_status: str
    evidence_note: Optional[str] = None
    changed_by: str = "Manual review"


class ListingCreate(BaseModel):
    vacancy_id: int
    platform: str
    listing_url: Optional[str] = None
    public_status: str = "UNKNOWN"
    notes: Optional[str] = None


class ReviewCreate(BaseModel):
    review_status: str = "REVIEWED"
    reviewer: str = "Manual reviewer"
    notes: Optional[str] = None


class VacancyOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    vacancy_code: str
    job_title: str
    company_name: str
    official_status: str
    source_name: str
    source_url: Optional[str] = None
    last_verified_at: Optional[datetime] = None
    created_at: datetime
    updated_at: Optional[datetime] = None


class ListingOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    vacancy_id: int
    platform: str
    listing_url: Optional[str] = None
    public_status: str
    last_checked_at: Optional[datetime] = None
    notes: Optional[str] = None
    created_at: datetime
