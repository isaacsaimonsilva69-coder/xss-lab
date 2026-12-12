
# TOILETCORP - Vulnerability Lab Module
# Educational demonstrations

from database import get_db


def get_user_by_username(username):
    conn = get_db()

    return conn.execute(
        "SELECT id, username, role FROM users WHERE username = ?",
        (username,)
    ).fetchone()


def get_debug_information():
    return {
        "application": "ToiletCorp Industries",
        "environment": "Local Vulnerable Lab",
        "database": "SQLite",
        "debug": False,
        "training": True
    }


def get_database_tables():
    conn = get_db()

    return conn.execute(
        """
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        """
    ).fetchall()
