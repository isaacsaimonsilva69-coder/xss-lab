
# =========================================================
# TOILETCORP INDUSTRIES
# Authentication Module
# LAB ONLY
# =========================================================

from flask import session
from database import get_db


def get_current_user():
    """
    Retorna o usuário atualmente autenticado.
    """
    user_id = session.get("user_id")

    if not user_id:
        return None

    conn = get_db()

    user = conn.execute(
        "SELECT id, username, role FROM users WHERE id = ?",
        (user_id,)
    ).fetchone()

    return user


def is_authenticated():
    """
    Verifica se existe uma sessão autenticada.
    """
    return session.get("user_id") is not None


def is_admin():
    """
    Verifica se o usuário possui role admin.
    """
    user = get_current_user()

    if not user:
        return False

    return user["role"] == "admin"


def logout_user():
    """
    Encerra a sessão do usuário.
    """
    session.clear()
