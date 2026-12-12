
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "lab_data" / "lab.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    DB_PATH.parent.mkdir(exist_ok=True)

    with get_db() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user'
        );

        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            price REAL
        );

        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            author TEXT,
            content TEXT
        );

        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            content TEXT
        );
        """)

        # Criar usuários de teste
        user_count = conn.execute(
            "SELECT COUNT(*) FROM users"
        ).fetchone()[0]

        if user_count == 0:
            conn.executemany(
                "INSERT INTO users(username,password,role) VALUES(?,?,?)",
                [
                    ("admin", "admin123", "admin"),
                    ("alice", "alice123", "user"),
                    ("bob", "bob123", "user")
                ]
            )

        # Criar produtos de teste
        product_count = conn.execute(
            "SELECT COUNT(*) FROM products"
        ).fetchone()[0]

        if product_count == 0:
            conn.executemany(
                "INSERT INTO products(name,description,price) VALUES(?,?,?)",
                [
                    (
                        "SoftCloud Ultra",
                        "Papel premium 4 camadas",
                        19.90
                    ),
                    (
                        "EcoRoll",
                        "Papel reciclado sustentável",
                        12.50
                    ),
                    (
                        "MegaPack",
                        "Pacote econômico familiar",
                        29.90
                    )
                ]
            )

        conn.commit()
