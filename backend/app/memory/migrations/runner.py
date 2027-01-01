import sqlite3

from backend.app.memory.migrations.v001_add_conversation_metadata import upgrade as v001_upgrade


def initialize_migration_table(connection: sqlite3.Connection) -> None:
    connection.execute("""
        CREATE TABLE IF NOT EXISTS schema_migrations (
            version TEXT PRIMARY KEY,
            applied_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
    """)


MIGRATIONS = [
    ("v001", v001_upgrade),
]


def run_migrations(connection: sqlite3.Connection) -> None:
    with connection:
        connection.execute("BEGIN IMMEDIATE")

        initialize_migration_table(connection)

        applied_versions = {
            row[0]
            for row in connection.execute(
                "SELECT version FROM schema_migrations"
            ).fetchall()
        }

        for version, upgrade in MIGRATIONS:
            if version in applied_versions:
                continue

            upgrade(connection)

            connection.execute(
                "INSERT INTO schema_migrations (version) VALUES (?)",
                (version,)
            )
