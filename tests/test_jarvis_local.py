import json
import plistlib
import stat
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from jarvis_local import launch_agent, render_brief, run


FIXTURE = Path(__file__).resolve().parents[1] / "examples" / "reminders-snapshot.json"
MONDAY = date(2027, 1, 11)


class LocalJarvisTest(unittest.TestCase):
    def test_fixture_creates_private_brief_and_run_status(self):
        with TemporaryDirectory() as folder:
            path = Path(folder)
            status = run(path, MONDAY, [], FIXTURE)
            self.assertEqual(status["result"], "success")
            self.assertEqual(status["task_count"], 4)
            self.assertEqual(json.loads((path / "status.json").read_text()), status)
            brief = path / "monday-brief.md"
            text = brief.read_text()
            for title in ("Confirm kickoff agenda", "Prepare product questions", "Review training outline"):
                self.assertIn(title, text)
            self.assertIn("Open items after this week: 1.", text)
            self.assertEqual(stat.S_IMODE(brief.stat().st_mode), 0o600)

    def test_failed_read_is_visible_and_preserves_last_preview(self):
        with TemporaryDirectory() as folder:
            path = Path(folder)
            self.assertEqual(run(path, MONDAY, [], FIXTURE)["result"], "success")
            original = (path / "monday-brief.md").read_text()
            with patch("jarvis_local.read_snapshot", side_effect=RuntimeError("Reminders permission required")):
                status = run(path, MONDAY, ["Sample Tasks"], None)
            self.assertEqual(status["result"], "failed")
            self.assertIn("permission required", json.loads((path / "status.json").read_text())["error"])
            self.assertEqual((path / "monday-brief.md").read_text(), original)

    def test_sunday_deadline_is_in_the_current_week(self):
        snapshot = {"capturedAt": "2027-01-11T15:30:00Z", "tasks": [
            {"id": "weekend", "title": "Sunday deadline", "due": "2027-01-17"},
        ]}
        text = render_brief(snapshot, MONDAY)
        self.assertIn("Sunday deadline", text)
        self.assertIn("Open items after this week: 0.", text)

    def test_launch_agent_has_monday_schedule_and_exact_list_arguments(self):
        agent = plistlib.loads(plistlib.dumps(launch_agent(Path("/tmp/local jarvis"), ["Example List"], 7, 30)))
        self.assertEqual(agent["StartCalendarInterval"], {"Weekday": 1, "Hour": 7, "Minute": 30})
        self.assertEqual(agent["ProgramArguments"][-2:], ["--list", "Example List"])


if __name__ == "__main__":
    unittest.main()
