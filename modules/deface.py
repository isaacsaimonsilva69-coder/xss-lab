
# TOILETCORP - Deface Lab Module
# Local training environment only

from pathlib import Path
from werkzeug.utils import secure_filename

BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "static" / "uploads"

ALLOWED_EXTENSIONS = {".html", ".htm"}


def allowed_file(filename):
    extension = Path(filename).suffix.lower()

    return extension in ALLOWED_EXTENSIONS


def save_html_file(file):
    if not file or not file.filename:
        return None

    if not allowed_file(file.filename):
        return None

    filename = secure_filename(file.filename)

    if not filename:
        return None

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    destination = UPLOAD_DIR / filename

    file.save(destination)

    return filename


def list_uploaded_files():
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    return [
        file.name
        for file in UPLOAD_DIR.iterdir()
        if file.is_file() and file.suffix.lower() in ALLOWED_EXTENSIONS
    ]
