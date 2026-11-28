
import sqlite3
from datetime import datetime

# Database file name
DB_NAME = "email_assistant.db"


# 1. Connect to Database
def get_connection():
    return sqlite3.connect(DB_NAME)


# 2. Create Database Table
def create_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS drafts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT NOT NULL,
            body TEXT NOT NULL,
            category TEXT DEFAULT 'Work',
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# 3. Save Email Draft
def save_draft(subject, body, category="Work"):

    conn = get_connection()
    cursor = conn.cursor()

    created_at = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    cursor.execute("""
        INSERT INTO drafts
        (subject, body, category, created_at)
        VALUES (?, ?, ?, ?)
    """, (subject, body, category, created_at))

    conn.commit()
    draft_id = cursor.lastrowid
    conn.close()

    return draft_id


# 4. Get All Saved Drafts
def get_all_drafts():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, subject, body, category, created_at
        FROM drafts
        ORDER BY id DESC
    """)

    drafts = cursor.fetchall()

    conn.close()

    return drafts


# 5. Get One Draft By ID
def get_draft_by_id(draft_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, subject, body, category, created_at
        FROM drafts
        WHERE id = ?
    """, (draft_id,))

    draft = cursor.fetchone()

    conn.close()

    return draft


# 6. Update Existing Draft
def update_draft(draft_id, subject, body, category):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE drafts
        SET subject = ?, body = ?, category = ?
        WHERE id = ?
    """, (subject, body, category, draft_id))

    conn.commit()
    updated = cursor.rowcount > 0
    conn.close()

    return updated


# 7. Delete Draft
def delete_draft(draft_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM drafts
        WHERE id = ?
    """, (draft_id,))

    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()

    return deleted


# Create table automatically
create_table()
