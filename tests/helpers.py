"""Shared runner for the helper script tests. Standard library only."""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"


class ScriptCase(unittest.TestCase):
    """Runs one helper script as a subprocess.

    HOME and CLAUDE_CONFIG_DIR point into a temporary folder and no other
    variable of the caller is passed on, so no real transcript, config or
    clipboard setting is read.
    """

    script = ""

    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.config = self.home / "claude-config"
        self.config.mkdir()

    def run_script(self, *args: str, cwd: Path | None = None) -> subprocess.CompletedProcess:
        env = {"PATH": os.environ.get("PATH", ""), "HOME": str(self.home),
               "CLAUDE_CONFIG_DIR": str(self.config), "PYTHONDONTWRITEBYTECODE": "1"}
        return subprocess.run([sys.executable, str(ROOT / self.script), *args], cwd=cwd or self.home,
                              env=env, capture_output=True, text=True, timeout=60)

    def ok(self, *args: str, cwd: Path | None = None) -> str:
        """Standard output of a run that must exit 0."""
        proc = self.run_script(*args, cwd=cwd)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return proc.stdout
