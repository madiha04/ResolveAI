
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "resolveai.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Open',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def create_ticket(title, description, category, priority):
    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO tickets
            (title, description, category, priority)
            VALUES (?, ?, ?, ?)
        """, (title, description, category, priority))

        return cursor.lastrowid


def get_tickets():
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT * FROM tickets
            ORDER BY created_at DESC, id DESC
        """).fetchall()

        return [dict(row) for row in rows]


def update_ticket_status(ticket_id, status):
    allowed_statuses = {"Open", "In Progress", "Resolved"}

    if status not in allowed_statuses:
        raise ValueError("Invalid ticket status")

    with get_connection() as connection:
        cursor = connection.execute("""
            UPDATE tickets
            SET status = ?
            WHERE id = ?
        """, (status, ticket_id))

        return cursor.rowcount > 0
    

def get_ticket_stats():
    with get_connection() as connection:
        row = connection.execute("""
            SELECT
                COUNT(*) AS total,

                COALESCE(SUM(
                    CASE WHEN status = 'Open'
                    THEN 1 ELSE 0 END
                ), 0) AS open,

                COALESCE(SUM(
                    CASE WHEN status = 'In Progress'
                    THEN 1 ELSE 0 END
                ), 0) AS in_progress,

                COALESCE(SUM(
                    CASE WHEN status = 'Resolved'
                    THEN 1 ELSE 0 END
                ), 0) AS resolved

            FROM tickets
        """).fetchone()

        return dict(row)

if __name__ == "__main__":
    create_database()
    print("ResolveAI database initialized successfully!")
