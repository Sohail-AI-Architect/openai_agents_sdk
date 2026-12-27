from pathlib import Path
import re


def database_path(name="conversation"):
    if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
        raise ValueError("Invalid session name")
    directory = Path(__file__).resolve().parent / ".sessions"
    directory.mkdir(mode=0o700, exist_ok=True)
    return directory / f"{name}.db"
