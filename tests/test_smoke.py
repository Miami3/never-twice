import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOOK = ROOT / "solution" / "scripts" / "session_start.py"


def run_hook(project, stdin=None):
    """Run the SessionStart hook the way Claude Code does: JSON on stdin."""
    if stdin is None:
        stdin = json.dumps({"hook_event_name": "SessionStart", "cwd": str(project)})
    env = {k: v for k, v in os.environ.items() if k != "CLAUDE_PROJECT_DIR"}
    return subprocess.run(
        [sys.executable, str(HOOK)], input=stdin, env=env, cwd=str(project),
        capture_output=True, text=True, timeout=30,
    )


class SessionStartSmokeTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name)
        subprocess.run(["git", "init", "-q", str(self.project)], check=True)

    def test_creates_empty_store_that_git_does_not_see(self):
        result = run_hook(self.project)

        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "", ""))
        store = self.project / ".claude" / "never-say-it-twice" / "memory.json"
        self.assertEqual(json.loads(store.read_text()), {"version": 1, "items": []})
        status = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=all"],
            cwd=str(self.project), capture_output=True, text=True, check=True,
        )
        self.assertEqual(status.stdout, "")

    def test_keeps_an_existing_store(self):
        run_hook(self.project)
        store = self.project / ".claude" / "never-say-it-twice" / "memory.json"
        store.write_text('{"version": 1, "items": [{"id": "kept"}]}')

        run_hook(self.project)

        self.assertEqual(json.loads(store.read_text())["items"], [{"id": "kept"}])

    def test_fails_open_on_bad_input(self):
        result = run_hook(self.project, stdin="not json")

        self.assertEqual((result.returncode, result.stdout), (0, ""))


if __name__ == "__main__":
    unittest.main()
