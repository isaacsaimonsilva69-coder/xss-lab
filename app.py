from flask import Flask, render_template, request, redirect, session
from flask import send_from_directory, url_for

from modules.deface import UPLOAD_DIR, save_html_file
from database import init_db, get_db

from pathlib import Path


app = Flask(__name__)

# LAB: segredo fraco intencional
app.secret_key = "toiletcorp-secret"

BASE_DIR = Path(__file__).parent
UPLOAD_DIR = BASE_DIR / "static" / "uploads"
LAB_DIR = BASE_DIR / "lab_data"

UPLOAD_DIR.mkdir(exist_ok=True)
LAB_DIR.mkdir(exist_ok=True)

@app.route("/")
def index():
    with get_db() as conn:
        products = conn.execute(
            "SELECT * FROM products"
        ).fetchall()

    return render_template("index.html", products=products)


@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        # LAB: SQL Injection intencional.
        # Use apenas dentro do ambiente local.
        with get_db() as conn:
            user = conn.execute(
                "SELECT * FROM users WHERE username=? AND password=?",
                (username, password)
            ).fetchone()

        if user:
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]

            return redirect("/admin")

        error = "Credenciais inválidas."

    return render_template("login.html", error=error)


@app.route("/admin")
def admin():
    if not session.get("user_id"):
        return redirect("/login")

    with get_db() as conn:
        users = conn.execute(
            "SELECT id, username, role FROM users"
        ).fetchall()

    return render_template("admin.html", users=users)


@app.route("/search")
def search():
    query = request.args.get("q", "")

    with get_db() as conn:
        products = conn.execute(
            "SELECT * FROM products WHERE name LIKE ?",
            (f"%{query}%",)
        ).fetchall()

    return render_template(
        "search.html",
        query=query,
        products=products
    )


@app.route("/comments", methods=["GET", "POST"])
def comments():
    if request.method == "POST":
        author = request.form.get("author", "Anonymous")
        content = request.form.get("content", "")

        with get_db() as conn:
            conn.execute(
                "INSERT INTO comments(author,content) VALUES(?,?)",
                (author, content)
            )

        return redirect("/comments")

    with get_db() as conn:
        comments = conn.execute(
            "SELECT * FROM comments ORDER BY id DESC"
        ).fetchall()

    return render_template("comments.html", comments=comments)


@app.route("/profile")
def profile():
    # LAB: IDOR demonstrativo
    user_id = request.args.get("id", "1")

    with get_db() as conn:
        user = conn.execute(
            "SELECT id, username, role FROM users WHERE id=?",
            (user_id,)
        ).fetchone()

    return render_template("profile.html", user=user)


@app.route("/debug")
def debug():
    # LAB: exposição de informações
    return {
        "application": "ToiletCorp",
        "environment": "VULNERABLE LAB",
        "debug": True,
        "framework": "Flask",
        "database": "SQLite"
    }


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


@app.route("/deface", methods=["GET", "POST"])
def deface():
    if request.method == "POST":
        uploaded_file = request.files.get("html")

        filename = save_html_file(uploaded_file)

        if not filename:
            return render_template(
                "deface.html",
                error="Arquivo HTML inválido."
            ), 400

        return redirect(url_for("deface_preview", filename=filename))

    return render_template("deface.html")


@app.route("/reset", methods=["POST"])
def reset():
    session.clear()
    init_db()
    return redirect("/")

@app.route("/deface/preview/<filename>")
def deface_preview(filename):
    return send_from_directory(
        UPLOAD_DIR,
        filename
    )

if __name__ == "__main__":
    init_db()

    print("=" * 40)
    print("TOILETCORP VULNERABLE LAB")
    print("http://127.0.0.1:5000")
    print("=" * 40)

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
