
# TOILETCORP - Admin Module

from database import get_db


def get_all_users():
    conn = get_db()

    return conn.execute(
        "SELECT id, username, role FROM users"
    ).fetchall()


def get_user_count():
    conn = get_db()

    result = conn.execute(
        "SELECT COUNT(*) AS total FROM users"
    ).fetchone()

    return result["total"]


def get_product_count():
    conn = get_db()

    result = conn.execute(
        "SELECT COUNT(*) AS total FROM products"
    ).fetchone()

    return result["total"]
