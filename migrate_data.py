
import sqlite3
from database import connect, initialize_database

SOURCE_DB = "campuscare.db"

TABLES = [
    "users",
    "complaints",
    "suggestions",
    "academic_records"
]


def migrate():
    initialize_database()

    source = sqlite3.connect(SOURCE_DB)
    source.row_factory = sqlite3.Row

    try:
        with connect() as target:

            # Avoid accidental duplicate migration.
            for table in TABLES:
                count = target.execute(
                    f"SELECT COUNT(*) FROM {table}"
                ).fetchone()[0]

                if count > 0:
                    raise RuntimeError(
                        f"Neon table '{table}' is not empty. "
                        "Migration stopped to protect existing data."
                    )

            for table in TABLES:
                rows = source.execute(
                    f"SELECT * FROM {table}"
                ).fetchall()

                if not rows:
                    print(f"{table}: 0 records")
                    continue

                columns = rows[0].keys()
                column_names = ", ".join(columns)
                placeholders = ", ".join(["%s"] * len(columns))

                query = f"""
                    INSERT INTO {table} ({column_names})
                    VALUES ({placeholders})
                """

                for row in rows:
                    target.execute(query, tuple(row))

                print(f"{table}: {len(rows)} records copied")

                # Reset the ID sequence after preserving original IDs.
                target.execute(f"""
                    SELECT setval(
                        pg_get_serial_sequence('{table}', 'id'),
                        COALESCE(MAX(id), 1),
                        COUNT(*) > 0
                    )
                    FROM {table}
                """)

        print("\nMigration completed successfully!")

    finally:
        source.close()


if __name__ == "__main__":
    migrate()
