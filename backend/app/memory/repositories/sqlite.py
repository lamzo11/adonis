import sqlite3
from contextlib import closing
from pathlib import Path
from backend.app.memory.migrations.runner import run_migrations
from backend.app.memory.repositories.base import ConversationRepository



class SQLiteConversationRepository:
    def __init__(self, database_path: Path):
        self.database_path = database_path

        self.database_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self._initialize_database()

    def _connect(self):
        connection = sqlite3.connect(self.database_path)
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def _initialize_database(self) -> None:
        with closing(self._connect()) as connection:
            with connection:
                connection.execute("""
                    CREATE TABLE IF NOT EXISTS conversations (
                        id TEXT PRIMARY KEY,
                        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                    )
                """)

                connection.execute("""
                    CREATE TABLE IF NOT EXISTS messages (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        conversation_id TEXT NOT NULL,
                        role TEXT NOT NULL,
                        content TEXT NOT NULL,
                        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

                        FOREIGN KEY (conversation_id)
                            REFERENCES conversations(id)
                            ON DELETE CASCADE
                    )
                """)

            run_migrations(connection)

    def create_conversation(self, conversation_id: str) -> None:
        with closing(self._connect()) as connection:
            with connection:
                connection.execute(
                    """
                    INSERT INTO conversations (id, updated_at)
                    VALUES (?, CURRENT_TIMESTAMP)
                    """,
                    (conversation_id,)
                )

    def get_messages(
        self,
        conversation_id: str
    ) -> list[dict[str, str]]:
        with closing(self._connect()) as connection:
            with connection:
                conversation = connection.execute(
                    "SELECT 1 FROM conversations WHERE id = ?",
                    (conversation_id,)
                ).fetchone()

                if conversation is None:
                    raise KeyError("Conversation not found")

                rows = connection.execute(
                    """
                    SELECT role, content
                    FROM messages
                    WHERE conversation_id = ?
                    ORDER BY id ASC
                    """,
                    (conversation_id,)
                ).fetchall()

                return [
                    {"role": role, "content": content}
                    for role, content in rows
                ]

    def add_message(
        self,
        conversation_id: str,
        role: str,
        content: str
    ) -> None:
        with closing(self._connect()) as connection:
            with connection:
                conversation = connection.execute(
                    "SELECT 1 FROM conversations WHERE id = ?",
                    (conversation_id,)
                ).fetchone()

                if conversation is None:
                    raise KeyError("Conversation not found")

                connection.execute(
                    """
                    INSERT INTO messages (conversation_id, role, content)
                    VALUES (?, ?, ?)
                    """,
                    (conversation_id, role, content)
                )
                connection.execute(
                    """
                    UPDATE conversations
                    SET updated_at = CURRENT_TIMESTAMP
                    WHERE id = ?
                    """,
                    (conversation_id,)
                )

    def delete_conversation(self, conversation_id: str) -> None:
        with closing(self._connect()) as connection:
            with connection:
                cursor = connection.execute(
                    "DELETE FROM conversations WHERE id = ?",
                    (conversation_id,)
                )

                if cursor.rowcount == 0:
                    raise KeyError("Conversation not found")

    def list_conversations(self) -> list[dict[str, str]]:
        with closing(self._connect()) as connection:
            rows = connection.execute(
                """
                SELECT id, title, created_at, updated_at
                FROM conversations
                ORDER BY updated_at DESC, created_at DESC
                """
            ).fetchall()

            return [
                {
                    "id": conversation_id,
                    "title": title,
                    "created_at": created_at,
                    "updated_at": updated_at
                }
                for conversation_id, title, created_at, updated_at in rows
            ]

    def rename_conversation(
        self,
        conversation_id: str,
        title: str
    ) -> None:
        with closing(self._connect()) as connection:
            with connection:
                cursor = connection.execute(
                    """
                    UPDATE conversations
                    SET title = ?, updated_at = CURRENT_TIMESTAMP
                    WHERE id = ?
                    """,
                    (title, conversation_id)
                )

                if cursor.rowcount == 0:
                    raise KeyError("Conversation not found")
