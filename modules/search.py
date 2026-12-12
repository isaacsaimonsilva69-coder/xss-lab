
# TOILETCORP - Search Module

from database import get_db


def search_products(query):
    conn = get_db()

    return conn.execute(
        """
        SELECT id, name, description, price
        FROM products
        WHERE name LIKE ? OR description LIKE ?
        """,
        (f"%{query}%", f"%{query}%")
    ).fetchall()


def get_all_products():
    conn = get_db()

    return conn.execute(
        "SELECT id, name, description, price FROM products"
    ).fetchall()
