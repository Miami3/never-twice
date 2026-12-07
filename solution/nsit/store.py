"""The project store: one versioned JSON file in a folder that ignores itself."""
import json
import os
import tempfile
from pathlib import Path

VERSION = 1
FOLDER = Path(".claude") / "never-say-it-twice"


def store_path(project):
    return Path(project) / FOLDER / "memory.json"


def ensure(project):
    """Create the store folder and an empty store; leave an existing store alone."""
    _ensure_folder(project)
    path = store_path(project)
    if not path.exists():
        save(project, {"version": VERSION, "items": []})
    return path


def save(project, data):
    """Replace the store atomically.

    Nothing checks `data` for secrets yet: add that check before saving anything
    a person or a session said.
    """
    _write_atomically(store_path(project), json.dumps(data, indent=2) + "\n")


def log_error(project, source, error):
    """Note a hook failure. Only the error's type: its message may quote a secret."""
    folder = _ensure_folder(project)
    with open(folder / "errors.log", "a", encoding="utf-8") as log:
        log.write("{}: {}\n".format(source, type(error).__name__))


def _ensure_folder(project):
    folder = Path(project) / FOLDER
    folder.mkdir(parents=True, exist_ok=True)
    ignore = folder / ".gitignore"
    if not ignore.exists():
        _write_atomically(ignore, "*\n")
    return folder


def _write_atomically(path, text):
    handle, temporary = tempfile.mkstemp(dir=str(path.parent), suffix=".tmp")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as out:
            out.write(text)
        os.replace(temporary, str(path))
    finally:
        if os.path.exists(temporary):
            os.remove(temporary)
