
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from sqlalchemy import MetaData, create_engine, func, select, text
from backend.database import Base
from backend import models

SQLITE_PATH = ROOT / "backend" / "vacancy_truth.db"

ROOT = Path(__file__).resolve().parents[1]
SQLITE_PATH = ROOT / "backend" / "vacancy_truth.db"

TABLES = [
    "vacancies",
    "listings",
    "status_history",
    "investigation_reviews",
    "audit_logs",
]


def main():
    url = os.getenv("NEON_DIRECT_DATABASE_URL")

    if not url:
        raise SystemExit("NEON_DIRECT_DATABASE_URL is missing.")

    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql+psycopg://", 1)
    elif url.startswith("postgresql://"):
        url = url.replace("postgresql://", "postgresql+psycopg://", 1)

    if not SQLITE_PATH.exists():
        raise SystemExit(f"SQLite database not found: {SQLITE_PATH}")

    source = create_engine(f"sqlite:///{SQLITE_PATH.as_posix()}")
    target = create_engine(url, pool_pre_ping=True)

    try:
        source_meta = MetaData()
        source_meta.reflect(bind=source)

        print("Creating Neon tables...")
        Base.metadata.create_all(target)

        with target.connect() as conn:
            for name in TABLES:
                count = conn.execute(
                    select(func.count()).select_from(Base.metadata.tables[name])
                ).scalar_one()

                print(f"{name}: {count} existing records")

                if count:
                    raise SystemExit(
                        "Destination is not empty. Migration cancelled."
                    )

        print("\nCopying records...")

        with target.begin() as target_conn:
            with source.connect() as source_conn:
                for name in TABLES:
                    rows = source_conn.execute(
                        select(source_meta.tables[name])
                    ).mappings().all()

                    if rows:
                        target_conn.execute(
                            Base.metadata.tables[name].insert(),
                            [dict(row) for row in rows],
                        )

                    print(f"{name}: copied {len(rows)}")

            for name in TABLES:
                target_conn.execute(
                    text(
                        f"""
                        SELECT setval(
                            pg_get_serial_sequence('{name}', 'id'),
                            COALESCE((SELECT MAX(id) FROM {name}), 1),
                            EXISTS (SELECT 1 FROM {name})
                        )
                        """
                    )
                )

        print("\nVerifying migration...")

        with source.connect() as source_conn, target.connect() as target_conn:
            for name in TABLES:
                source_count = source_conn.execute(
                    select(func.count()).select_from(source_meta.tables[name])
                ).scalar_one()

                target_count = target_conn.execute(
                    select(func.count()).select_from(Base.metadata.tables[name])
                ).scalar_one()

                print(
                    f"{name}: SQLite={source_count}, "
                    f"Neon={target_count}"
                )

                if source_count != target_count:
                    raise SystemExit("Record count mismatch!")

        print("\nSUCCESS: Migration verified.")

    finally:
        source.dispose()
        target.dispose()


if __name__ == "__main__":
    main()
