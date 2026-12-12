
# TOILETCORP - Comments Module

from database import get_db


def get_all_comments():
    conn = get_db()

    return conn.execute(
        "SELECT id, author, content FROM comments ORDER BY id DESC"
    ).fetchall()


def add_comment(author, content):
    conn = get_db()

    conn.execute(
        "INSERT INTO comments (author, content) VALUES (?, ?)",
        (author, content)
    )

    conn.commit()


def delete_comment(comment_id):
    conn = get_db()

    conn.execute(
        "DELETE FROM comments WHERE id = ?",
        (comment_id,)
    )

    conn.commit()
