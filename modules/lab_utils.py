
# TOILETCORP - Lab Utilities

from pathlib import Path
import json
import datetime


BASE_DIR = Path(__file__).resolve().parent.parent
LAB_DIR = BASE_DIR / "lab_data"


def get_lab_path(filename):
    LAB_DIR.mkdir(parents=True, exist_ok=True)

    return LAB_DIR / filename


def write_lab_log(event, details=""):
    log_path = get_lab_path("lab.log")

    timestamp = datetime.datetime.now().isoformat(
        timespec="seconds"
    )

    entry = {
        "timestamp": timestamp,
        "event": event,
        "details": details
    }

    with open(log_path, "a", encoding="utf-8") as file:
        file.write(json.dumps(entry, ensure_ascii=False) + "\n")


def read_lab_logs():
    log_path = get_lab_path("lab.log")

    if not log_path.exists():
        return []

    with open(log_path, "r", encoding="utf-8") as file:
        return file.readlines()
