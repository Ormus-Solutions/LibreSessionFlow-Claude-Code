"""plugins/grab/bin/grab.py with --dry-run on the fixture transcript."""
import shutil
import unittest

from helpers import FIXTURES, ScriptCase

SESSION = "session-0001"


class GrabTest(ScriptCase):
    script = "plugins/grab/bin/grab.py"

    def setUp(self) -> None:
        super().setUp()
        project = self.config / "projects" / "demo-project"
        project.mkdir(parents=True)
        shutil.copy(FIXTURES / "grab" / "transcript.jsonl", project / f"{SESSION}.jsonl")

    def grab(self, *args: str) -> str:
        return self.ok("--dry-run", "--session-id", SESSION, *args)

    def test_default_source_is_the_latest_shell_command(self):
        # The newer "grab.py --dry-run" call in the fixture is skipped on purpose.
        self.assertEqual(self.grab(), "make test\n")

    def test_count_joins_the_newest_commands_with_a_blank_line(self):
        self.assertEqual(self.grab("--count", "2"), "make test\n\nmake build\n")

    def test_skip_passes_over_the_newest_command(self):
        self.assertEqual(self.grab("--skip", "1"), "make build\n")

    def test_all_takes_every_command(self):
        self.assertEqual(self.grab("--all"), "make test\n\nmake build\n")

    def test_link_is_the_latest_url_without_the_trailing_comma(self):
        # The newer https://example.org/{id} in the fixture is a placeholder and is skipped.
        self.assertEqual(self.grab("link"), "https://example.org/report?id=42\n")

    def test_url_is_another_name_for_link(self):
        self.assertEqual(self.grab("url", "--count", "2"),
                         "https://example.org/report?id=42\n\nhttps://example.com/docs/build\n")

    def test_message_is_the_latest_reply(self):
        self.assertEqual(self.grab("message"),
                         "Here is the draft:\n\n---\nHello team,\nthe tests pass.\n---\n\n"
                         "Report: https://example.org/report?id=42, template: https://example.org/{id}\n")

    def test_message_skip_joins_the_text_blocks_of_the_earlier_turn(self):
        self.assertEqual(self.grab("msg", "--skip", "1"),
                         "Running it now.\n\nBuild passed. See https://example.com/docs/build.\n")

    def test_hr_keeps_the_text_between_the_rules(self):
        self.assertEqual(self.grab("message", "--hr"), "Hello team,\nthe tests pass.\n")

    def test_without_a_session_id_the_newest_transcript_is_read(self):
        self.assertEqual(self.ok("--dry-run"), "make test\n")

    def test_skip_past_the_last_item_fails(self):
        proc = self.run_script("--dry-run", "--session-id", SESSION, "--skip", "5")
        self.assertEqual(proc.returncode, 1)
        self.assertEqual(proc.stderr.strip(), "grab: nothing left after --skip 5")

    def test_unknown_source_fails(self):
        proc = self.run_script("--dry-run", "--session-id", SESSION, "nope")
        self.assertEqual(proc.returncode, 1)
        self.assertEqual(proc.stderr.strip(), "grab: unknown source 'nope'. Use session, link, or message.")

    def test_no_transcript_fails(self):
        shutil.rmtree(self.config / "projects")
        proc = self.run_script("--dry-run")
        self.assertEqual(proc.returncode, 1)
        self.assertEqual(proc.stderr.strip(),
                         f"grab: no session transcript found under {self.config / 'projects'}")


if __name__ == "__main__":
    unittest.main()
