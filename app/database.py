import sqlite3
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "vacancy_truth.db"


def now_utc():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def log_event(conn, event_type, entity_type, entity_id, details):
    conn.execute("""
        INSERT INTO audit_log (
            event_type, entity_type, entity_id, details, created_at
        ) VALUES (?, ?, ?, ?, ?)
    """, (event_type, entity_type, entity_id, details, now_utc()))


def initialize_database():
    with get_connection() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS vacancies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vacancy_code TEXT UNIQUE NOT NULL,
                job_title TEXT NOT NULL,
                company TEXT NOT NULL,
                official_status TEXT NOT NULL,
                source_name TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS listings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vacancy_id INTEGER NOT NULL,
                platform TEXT NOT NULL,
                listing_url TEXT,
                listing_status TEXT NOT NULL,
                last_checked TEXT NOT NULL,
                notes TEXT DEFAULT '',
                FOREIGN KEY (vacancy_id)
                    REFERENCES vacancies(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS status_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vacancy_id INTEGER NOT NULL,
                previous_status TEXT,
                new_status TEXT NOT NULL,
                source_name TEXT NOT NULL,
                changed_at TEXT NOT NULL,
                FOREIGN KEY (vacancy_id)
                    REFERENCES vacancies(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS audit_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_type TEXT NOT NULL,
                entity_type TEXT NOT NULL,
                entity_id INTEGER,
                details TEXT NOT NULL,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS review_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                listing_id INTEGER NOT NULL,
                decision TEXT NOT NULL,
                reviewer TEXT NOT NULL,
                notes TEXT DEFAULT '',
                reviewed_at TEXT NOT NULL,
                FOREIGN KEY (listing_id)
                    REFERENCES listings(id) ON DELETE CASCADE
            );

            CREATE INDEX IF NOT EXISTS idx_listing_vacancy
                ON listings(vacancy_id);

            CREATE INDEX IF NOT EXISTS idx_history_vacancy
                ON status_history(vacancy_id);

            CREATE INDEX IF NOT EXISTS idx_audit_created
                ON audit_log(created_at);
        """)

        count = conn.execute(
            "SELECT COUNT(*) FROM vacancies"
        ).fetchone()[0]

        if count == 0:
            timestamp = now_utc()

            sample_vacancies = [
                ("VT-001", "Data Analyst", "Example Technologies",
                 "ACTIVE", "Employer ATS", timestamp, timestamp),
                ("VT-002", "Python Developer", "Example Digital",
                 "FILLED", "Employer ATS", timestamp, timestamp),
                ("VT-003", "Business Analyst", "Example Solutions",
                 "PAUSED", "Employer ATS", timestamp, timestamp),
            ]

            conn.executemany("""
                INSERT INTO vacancies (
                    vacancy_code, job_title, company,
                    official_status, source_name,
                    created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """, sample_vacancies)

            sample_listings = [
                (1, "Company Careers Page", "", "ACTIVE",
                 timestamp, "Illustrative demonstration record"),
                (1, "Example Job Board", "", "ACTIVE",
                 timestamp, "Illustrative demonstration record"),
                (2, "Example Job Board", "", "ACTIVE",
                 timestamp, "Illustrative demonstration record"),
                (3, "Company Careers Page", "", "ACTIVE",
                 timestamp, "Illustrative demonstration record"),
            ]

            conn.executemany("""
                INSERT INTO listings (
                    vacancy_id, platform, listing_url,
                    listing_status, last_checked, notes
                ) VALUES (?, ?, ?, ?, ?, ?)
            """, sample_listings)

            log_event(
                conn, "DEMO_DATA_CREATED", "SYSTEM", None,
                "Illustrative sample records initialized"
            )


def get_vacancies():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT * FROM vacancies ORDER BY id DESC
        """).fetchall()
        return [dict(row) for row in rows]


def get_listings():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT
                l.*,
                v.vacancy_code,
                v.job_title,
                v.company,
                v.official_status,
                v.source_name
            FROM listings l
            JOIN vacancies v ON v.id = l.vacancy_id
            ORDER BY l.id DESC
        """).fetchall()
        return [dict(row) for row in rows]


def add_vacancy(code, title, company, status, source):
    timestamp = now_utc()

    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO vacancies (
                vacancy_code, job_title, company,
                official_status, source_name,
                created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            code.strip().upper(),
            title.strip(),
            company.strip(),
            status,
            source.strip(),
            timestamp,
            timestamp,
        ))

        vacancy_id = cursor.lastrowid

        conn.execute("""
            INSERT INTO status_history (
                vacancy_id, previous_status, new_status,
                source_name, changed_at
            ) VALUES (?, ?, ?, ?, ?)
        """, (vacancy_id, None, status, source.strip(), timestamp))

        log_event(
            conn, "VACANCY_CREATED", "VACANCY",
            vacancy_id, f"Created vacancy {code.strip().upper()}"
        )


def update_vacancy_status(vacancy_id, status):
    timestamp = now_utc()

    with get_connection() as conn:
        current = conn.execute("""
            SELECT official_status, source_name
            FROM vacancies WHERE id = ?
        """, (vacancy_id,)).fetchone()

        if current is None:
            raise ValueError("Vacancy not found")

        previous = current["official_status"]

        if previous == status:
            return

        conn.execute("""
            UPDATE vacancies
            SET official_status = ?, updated_at = ?
            WHERE id = ?
        """, (status, timestamp, vacancy_id))

        conn.execute("""
            INSERT INTO status_history (
                vacancy_id, previous_status, new_status,
                source_name, changed_at
            ) VALUES (?, ?, ?, ?, ?)
        """, (
            vacancy_id, previous, status,
            current["source_name"], timestamp
        ))

        log_event(
            conn, "STATUS_CHANGED", "VACANCY",
            vacancy_id, f"{previous} -> {status}"
        )


def add_listing(vacancy_id, platform, url, status, notes):
    timestamp = now_utc()

    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO listings (
                vacancy_id, platform, listing_url,
                listing_status, last_checked, notes
            ) VALUES (?, ?, ?, ?, ?, ?)
        """, (
            vacancy_id,
            platform.strip(),
            url.strip(),
            status,
            timestamp,
            notes.strip(),
        ))

        listing_id = cursor.lastrowid

        log_event(
            conn, "LISTING_ADDED", "LISTING",
            listing_id, f"Added observation from {platform.strip()}"
        )


def update_listing(listing_id, status, notes):
    timestamp = now_utc()

    with get_connection() as conn:
        current = conn.execute("""
            SELECT listing_status FROM listings WHERE id = ?
        """, (listing_id,)).fetchone()

        if current is None:
            raise ValueError("Listing not found")

        previous = current["listing_status"]

        conn.execute("""
            UPDATE listings
            SET listing_status = ?, last_checked = ?, notes = ?
            WHERE id = ?
        """, (status, timestamp, notes.strip(), listing_id))

        log_event(
            conn, "LISTING_OBSERVED", "LISTING",
            listing_id, f"{previous} -> {status}"
        )


def get_status_history():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT h.*, v.vacancy_code, v.job_title, v.company
            FROM status_history h
            JOIN vacancies v ON v.id = h.vacancy_id
            ORDER BY h.changed_at DESC
        """).fetchall()
        return [dict(row) for row in rows]


def get_audit_log():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT * FROM audit_log
            ORDER BY created_at DESC
            LIMIT 200
        """).fetchall()
        return [dict(row) for row in rows]


def add_review(listing_id, decision, reviewer, notes):
    timestamp = now_utc()

    with get_connection() as conn:
        conn.execute("""
            INSERT INTO review_records (
                listing_id, decision, reviewer, notes, reviewed_at
            ) VALUES (?, ?, ?, ?, ?)
        """, (
            listing_id, decision, reviewer.strip(),
            notes.strip(), timestamp
        ))

        log_event(
            conn, "REVIEW_RECORDED", "LISTING",
            listing_id, f"Review decision: {decision}"
        )


def get_reviews():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT
                r.*,
                l.platform,
                l.vacancy_id,
                v.vacancy_code,
                v.job_title
            FROM review_records r
            JOIN listings l ON l.id = r.listing_id
            JOIN vacancies v ON v.id = l.vacancy_id
            ORDER BY r.reviewed_at DESC
        """).fetchall()
        return [dict(row) for row in rows]

