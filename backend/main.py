
from contextlib import asynccontextmanager
from datetime import datetime, timezone, timedelta

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

if __package__:
    from .database import Base, engine, get_db
    from . import models, schemas
else:
    from database import Base, engine, get_db
    import models
    import schemas


def now_utc():
    return datetime.now(timezone.utc)


def classify_vacancy(vacancy):
    if not vacancy.listings:
        return "UNVERIFIED"

    official = vacancy.official_status.upper()
    public_statuses = [item.public_status.upper() for item in vacancy.listings]

    if official in {"FILLED", "PAUSED", "CANCELLED"}:
        if "ACTIVE" in public_statuses:
            return "MISMATCH"

    if official == "ACTIVE":
        if any(status in {"EXPIRED", "REMOVED"} for status in public_statuses):
            return "REVIEW"

    if official == "UNKNOWN" or "UNKNOWN" in public_statuses:
        return "UNVERIFIED"

    cutoff = now_utc() - timedelta(days=7)

    for listing in vacancy.listings:
        checked = listing.last_checked_at
        if checked is None:
            return "UNVERIFIED"
        if checked.tzinfo is None:
            checked = checked.replace(tzinfo=timezone.utc)
        if checked < cutoff:
            return "STALE"

    return "CONSISTENT"


def seed_demo_data(db):
    if db.query(models.Vacancy).count() > 0:
        return

    examples = [
        {
            "vacancy_code": "VT-001",
            "job_title": "Data Analyst",
            "company_name": "Example Technologies",
            "official_status": "ACTIVE",
            "source_name": "Demonstration employer record",
            "listings": [
                ("Example Job Board A", "ACTIVE"),
                ("Example Job Board B", "ACTIVE"),
            ],
        },
        {
            "vacancy_code": "VT-002",
            "job_title": "Python Developer",
            "company_name": "Example Digital",
            "official_status": "FILLED",
            "source_name": "Demonstration employer record",
            "listings": [
                ("Example Job Board A", "ACTIVE"),
            ],
        },
        {
            "vacancy_code": "VT-003",
            "job_title": "Business Analyst",
            "company_name": "Example Solutions",
            "official_status": "PAUSED",
            "source_name": "Demonstration employer record",
            "listings": [
                ("Example Job Board B", "ACTIVE"),
            ],
        },
    ]

    for example in examples:
        listing_data = example.pop("listings")
        vacancy = models.Vacancy(**example)
        db.add(vacancy)
        db.flush()

        for platform, status in listing_data:
            db.add(
                models.Listing(
                    vacancy_id=vacancy.id,
                    platform=platform,
                    public_status=status,
                    listing_url=None,
                    notes="Demonstration data only. Not a live platform observation.",
                    last_checked_at=now_utc(),
                )
            )

    db.commit()


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = next(get_db())
    try:
        seed_demo_data(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="Vacancy Truth Layer API",
    description="Research prototype for evidence-based vacancy status reconciliation.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "application": "Vacancy Truth Layer",
        "status": "running",
        "notice": "Research prototype. Demonstration records are not live verification.",
    }


@app.get("/api/health")
def health():
    return {"status": "healthy"}


@app.get("/api/dashboard")
def dashboard(db: Session = Depends(get_db)):
    vacancies = db.query(models.Vacancy).all()

    counts = {
        "total_vacancies": len(vacancies),
        "active": 0,
        "mismatches": 0,
        "stale": 0,
        "unverified": 0,
        "consistent": 0,
        "review": 0,
    }

    for vacancy in vacancies:
        result = classify_vacancy(vacancy)
        if result == "MISMATCH":
            counts["mismatches"] += 1
        elif result == "STALE":
            counts["stale"] += 1
        elif result == "UNVERIFIED":
            counts["unverified"] += 1
        elif result == "CONSISTENT":
            counts["consistent"] += 1
        elif result == "REVIEW":
            counts["review"] += 1

        if vacancy.official_status.upper() == "ACTIVE":
            counts["active"] += 1

    return counts


@app.get("/api/vacancies")
def list_vacancies(db: Session = Depends(get_db)):
    vacancies = db.query(models.Vacancy).order_by(models.Vacancy.id).all()

    results = []
    for vacancy in vacancies:
        item = schemas.VacancyOut.model_validate(vacancy).model_dump()
        item["classification"] = classify_vacancy(vacancy)
        item["listing_count"] = len(vacancy.listings)
        results.append(item)

    return results


@app.post("/api/vacancies", response_model=schemas.VacancyOut)
def create_vacancy(payload: schemas.VacancyCreate, db: Session = Depends(get_db)):
    existing = db.query(models.Vacancy).filter_by(
        vacancy_code=payload.vacancy_code
    ).first()

    if existing:
        raise HTTPException(status_code=409, detail="Vacancy code already exists")

    vacancy = models.Vacancy(**payload.model_dump())
    db.add(vacancy)
    db.flush()

    db.add(
        models.AuditLog(
            action="VACANCY_CREATED",
            entity_type="vacancy",
            entity_id=vacancy.id,
            details=f"Created vacancy {vacancy.vacancy_code}",
        )
    )
    db.commit()
    db.refresh(vacancy)
    return vacancy


@app.patch("/api/vacancies/{vacancy_id}/status")
def update_vacancy_status(
    vacancy_id: int,
    payload: schemas.VacancyStatusUpdate,
    db: Session = Depends(get_db),
):
    vacancy = db.query(models.Vacancy).filter_by(id=vacancy_id).first()

    if not vacancy:
        raise HTTPException(status_code=404, detail="Vacancy not found")

    previous = vacancy.official_status
    vacancy.official_status = payload.official_status.upper()
    vacancy.last_verified_at = now_utc()
    vacancy.updated_at = now_utc()

    db.add(
        models.StatusHistory(
            vacancy_id=vacancy.id,
            previous_status=previous,
            new_status=vacancy.official_status,
            evidence_note=payload.evidence_note,
            changed_by=payload.changed_by,
        )
    )

    db.add(
        models.AuditLog(
            action="VACANCY_STATUS_UPDATED",
            entity_type="vacancy",
            entity_id=vacancy.id,
            details=f"{previous} -> {vacancy.official_status}",
        )
    )

    db.commit()

    return {
        "message": "Vacancy status updated",
        "vacancy_id": vacancy.id,
        "previous_status": previous,
        "new_status": vacancy.official_status,
        "classification": classify_vacancy(vacancy),
    }


@app.get("/api/listings")
def list_listings(db: Session = Depends(get_db)):
    listings = db.query(models.Listing).order_by(models.Listing.id).all()

    return [
        {
            **schemas.ListingOut.model_validate(item).model_dump(),
            "job_title": item.vacancy.job_title,
            "company_name": item.vacancy.company_name,
            "vacancy_code": item.vacancy.vacancy_code,
            "classification": classify_vacancy(item.vacancy),
        }
        for item in listings
    ]


@app.post("/api/listings", response_model=schemas.ListingOut)
def create_listing(payload: schemas.ListingCreate, db: Session = Depends(get_db)):
    vacancy = db.query(models.Vacancy).filter_by(id=payload.vacancy_id).first()

    if not vacancy:
        raise HTTPException(status_code=404, detail="Vacancy not found")

    listing = models.Listing(
        **payload.model_dump(),
        last_checked_at=now_utc(),
    )
    db.add(listing)
    db.flush()

    db.add(
        models.AuditLog(
            action="LISTING_CREATED",
            entity_type="listing",
            entity_id=listing.id,
            details=f"Added listing on {listing.platform}",
        )
    )

    db.commit()
    db.refresh(listing)
    return listing


@app.post("/api/listings/{listing_id}/review")
def review_listing(
    listing_id: int,
    payload: schemas.ReviewCreate,
    db: Session = Depends(get_db),
):
    listing = db.query(models.Listing).filter_by(id=listing_id).first()

    if not listing:
        raise HTTPException(status_code=404, detail="Listing not found")

    review = models.InvestigationReview(
        listing_id=listing.id,
        **payload.model_dump(),
    )
    db.add(review)

    db.add(
        models.AuditLog(
            action="LISTING_REVIEWED",
            entity_type="listing",
            entity_id=listing.id,
            details=f"Review status: {payload.review_status}",
        )
    )

    db.commit()
    db.refresh(review)

    return {
        "message": "Review recorded",
        "review_id": review.id,
        "listing_id": listing.id,
        "review_status": review.review_status,
    }


@app.get("/api/history/{vacancy_id}")
def vacancy_history(vacancy_id: int, db: Session = Depends(get_db)):
    vacancy = db.query(models.Vacancy).filter_by(id=vacancy_id).first()

    if not vacancy:
        raise HTTPException(status_code=404, detail="Vacancy not found")

    return [
        {
            "id": item.id,
            "previous_status": item.previous_status,
            "new_status": item.new_status,
            "evidence_note": item.evidence_note,
            "changed_by": item.changed_by,
            "created_at": item.created_at,
        }
        for item in db.query(models.StatusHistory)
        .filter_by(vacancy_id=vacancy_id)
        .order_by(models.StatusHistory.created_at.desc())
        .all()
    ]


@app.get("/api/audit")
def audit_log(db: Session = Depends(get_db)):
    entries = db.query(models.AuditLog).order_by(
        models.AuditLog.created_at.desc()
    ).limit(100).all()

    return [
        {
            "id": item.id,
            "action": item.action,
            "entity_type": item.entity_type,
            "entity_id": item.entity_id,
            "details": item.details,
            "created_at": item.created_at,
        }
        for item in entries
    ]


@app.get("/api/reviews")
def list_reviews(db: Session = Depends(get_db)):
    reviews = db.query(models.InvestigationReview).order_by(
        models.InvestigationReview.created_at.desc()
    ).all()

    return [
        {
            "id": item.id,
            "listing_id": item.listing_id,
            "review_status": item.review_status,
            "reviewer": item.reviewer,
            "notes": item.notes,
            "created_at": item.created_at,
        }
        for item in reviews
    ]
