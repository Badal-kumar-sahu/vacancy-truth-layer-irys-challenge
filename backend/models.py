
from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import relationship

if __package__:
    from .database import Base
else:
    from database import Base


def utc_now():
    return datetime.now(timezone.utc)


class Vacancy(Base):
    __tablename__ = "vacancies"

    id = Column(Integer, primary_key=True, index=True)
    vacancy_code = Column(String(30), unique=True, index=True, nullable=False)
    job_title = Column(String(200), nullable=False)
    company_name = Column(String(200), nullable=False)
    official_status = Column(String(30), default="UNKNOWN", nullable=False)
    source_name = Column(String(200), default="Employer-provided", nullable=False)
    source_url = Column(Text, nullable=True)
    last_verified_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), default=utc_now, nullable=False)
    updated_at = Column(DateTime(timezone=True), default=utc_now, onupdate=utc_now)

    listings = relationship(
        "Listing",
        back_populates="vacancy",
        cascade="all, delete-orphan",
    )
    history = relationship(
        "StatusHistory",
        back_populates="vacancy",
        cascade="all, delete-orphan",
    )


class Listing(Base):
    __tablename__ = "listings"

    id = Column(Integer, primary_key=True, index=True)
    vacancy_id = Column(Integer, ForeignKey("vacancies.id"), nullable=False)
    platform = Column(String(100), nullable=False)
    listing_url = Column(Text, nullable=True)
    public_status = Column(String(30), default="UNKNOWN", nullable=False)
    last_checked_at = Column(DateTime(timezone=True), nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), default=utc_now, nullable=False)

    vacancy = relationship("Vacancy", back_populates="listings")
    reviews = relationship(
        "InvestigationReview",
        back_populates="listing",
        cascade="all, delete-orphan",
    )


class StatusHistory(Base):
    __tablename__ = "status_history"

    id = Column(Integer, primary_key=True, index=True)
    vacancy_id = Column(Integer, ForeignKey("vacancies.id"), nullable=False)
    previous_status = Column(String(30), nullable=True)
    new_status = Column(String(30), nullable=False)
    evidence_note = Column(Text, nullable=True)
    changed_by = Column(String(150), default="Manual review", nullable=False)
    created_at = Column(DateTime(timezone=True), default=utc_now, nullable=False)

    vacancy = relationship("Vacancy", back_populates="history")


class InvestigationReview(Base):
    __tablename__ = "investigation_reviews"

    id = Column(Integer, primary_key=True, index=True)
    listing_id = Column(Integer, ForeignKey("listings.id"), nullable=False)
    review_status = Column(String(30), default="PENDING", nullable=False)
    reviewer = Column(String(150), default="Manual reviewer", nullable=False)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), default=utc_now, nullable=False)

    listing = relationship("Listing", back_populates="reviews")


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    action = Column(String(100), nullable=False)
    entity_type = Column(String(100), nullable=False)
    entity_id = Column(Integer, nullable=True)
    details = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), default=utc_now, nullable=False)
