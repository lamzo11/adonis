import sqlite3


def upgrade(connection: sqlite3.Connection) -> None:
    connection.execute("""
        ALTER TABLE conversations
        ADD COLUMN title TEXT NOT NULL DEFAULT 'New conversation'
    """)
    connection.execute("""
        ALTER TABLE conversations
        ADD COLUMN updated_at TEXT NOT NULL DEFAULT ''
    """)

    connection.execute("""
        UPDATE conversations
        SET updated_at = created_at
        WHERE updated_at = ''
    """)
