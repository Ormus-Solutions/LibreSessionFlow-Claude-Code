"""plugins/maintain/bin/usage.py with --config-dir on tests/fixtures/usage/config."""
import json
import unittest

from helpers import FIXTURES, ScriptCase

SRC = FIXTURES / "usage"

REPORT = """\
# Usage from 2 transcript(s) in config/projects

## Skills

| Name | Uses |
|---|---|
| pickup | 2 |

## Slash commands (built-ins excluded)

| Name | Uses |
|---|---|
| handoff | 2 |

## Subagents

| Name | Uses |
|---|---|
| reviewer | 2 |

## MCP servers (tool calls)

| Name | Uses |
|---|---|
| notes | 2 |
| calendar | 1 |

## Never used in the scanned transcripts

- skills (1 of 2): absorb
- commands (1 of 2): dev:lint
- agents (1 of 2): planner
"""


class UsageTest(ScriptCase):
    script = "plugins/maintain/bin/usage.py"

    def usage(self, *args: str) -> str:
        return self.ok("--config-dir", "config", *args, cwd=SRC)

    def test_text_report(self):
        self.assertEqual(self.usage(), REPORT)

    def test_json_report_parses_and_holds_the_same_counts(self):
        self.assertEqual(json.loads(self.usage("--json")), {
            "transcripts": 2,
            "counts": {
                "skills": {"pickup": 2},
                "commands": {"handoff": 2},
                "agents": {"reviewer": 2},
                "mcp_servers": {"notes": 2, "calendar": 1},
            },
            "inventory": {
                "skills": ["absorb", "pickup"],
                "commands": ["dev:lint", "handoff"],
                "agents": ["planner", "reviewer"],
            },
            "unused": {"skills": ["absorb"], "commands": ["dev:lint"], "agents": ["planner"]},
        })

    def test_recent_limits_the_transcripts_scanned(self):
        self.assertEqual(json.loads(self.usage("--json", "--recent", "1"))["transcripts"], 1)

    def test_empty_config_reports_nothing(self):
        # No --config-dir: the script falls back to CLAUDE_CONFIG_DIR, an empty temporary folder here.
        report = json.loads(self.ok("--json"))
        self.assertEqual(report["transcripts"], 0)
        self.assertEqual(report["counts"], {"skills": {}, "commands": {}, "agents": {}, "mcp_servers": {}})
        self.assertEqual(report["inventory"], {"skills": [], "commands": [], "agents": []})


if __name__ == "__main__":
    unittest.main()
