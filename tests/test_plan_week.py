import json
import unittest
from datetime import timedelta
from pathlib import Path

from plan_week import plan_week, read_time


class WeeklyPlanTest(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).resolve().parents[1] / "examples" / "sample-week.json"
        self.snapshot = json.loads(path.read_text())

    def test_prioritizes_client_work_and_preserves_commitments(self):
        plan = plan_week(self.snapshot)
        self.assertEqual(
            [block["task"]["id"] for block in plan["blocks"]],
            ["example-2", "example-1", "example-3"],
        )
        self.assertTrue(plan["blocks"][0]["overdue"])
        self.assertEqual(
            [decision["task"]["id"] for decision in plan["decisions"]],
            ["example-4", "example-5"],
        )
        self.assertIn("deadline", plan["decisions"][0]["reason"])

    def test_blocks_avoid_busy_time_and_each_other(self):
        blocks = plan_week(self.snapshot)["blocks"]
        times = sorted((read_time(block["start"]), read_time(block["end"])) for block in blocks)
        busy = self.snapshot["busy"][0]
        for start, end in times:
            self.assertTrue(end <= read_time(busy["start"]) or start >= read_time(busy["end"]))
        for (_, end), (start, _) in zip(times, times[1:]):
            self.assertLessEqual(end, start)

    def test_utc_busy_time_retains_local_deadline(self):
        self.snapshot["work_windows"] = [
            {"start": "2027-01-11T16:00-08:00", "end": "2027-01-11T17:00-08:00"}
        ]
        self.snapshot["busy"] = [{"start": "2027-01-12T00:00Z", "end": "2027-01-12T00:15Z"}]
        self.snapshot["tasks"] = [self.snapshot["tasks"][0]]
        block = plan_week(self.snapshot)["blocks"][0]
        self.assertEqual(read_time(block["start"]).utcoffset(), timedelta(hours=-8))
        self.assertEqual(block["start"], "2027-01-11T16:15-08:00")

    def test_empty_calendar_capacity_keeps_all_open_items(self):
        self.snapshot["work_windows"] = []
        plan = plan_week(self.snapshot)
        self.assertEqual(plan["blocks"], [])
        self.assertEqual(len(plan["decisions"]), 5)

    def test_rejects_duplicate_task_ids(self):
        self.snapshot["tasks"].append(self.snapshot["tasks"][0])
        with self.assertRaisesRegex(ValueError, "unique"):
            plan_week(self.snapshot)

    def test_rejects_overlapping_work_windows(self):
        self.snapshot["work_windows"].append(self.snapshot["work_windows"][0])
        with self.assertRaisesRegex(ValueError, "overlap"):
            plan_week(self.snapshot)

    def test_requires_explicit_timezone(self):
        with self.assertRaisesRegex(ValueError, "UTC offset"):
            read_time("2027-01-11T09:00")


if __name__ == "__main__":
    unittest.main()
