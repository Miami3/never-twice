"""SessionStart hook: make sure the project has a store. Fails open."""
import json
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # keep the installed plugin folder clean
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from nsit import store  # noqa: E402


def main():
    project = os.environ.get("CLAUDE_PROJECT_DIR")
    try:
        event = json.load(sys.stdin)
        project = project or event["cwd"]
        store.ensure(project)
    except Exception as error:
        try:
            store.log_error(project or os.getcwd(), "session_start", error)
        except Exception:
            pass  # nowhere to write: still never stop the session
    return 0


if __name__ == "__main__":
    sys.exit(main())
