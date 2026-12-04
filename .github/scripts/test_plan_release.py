import unittest

import plan_release as planner

PUBLISHED_AT = {
    "1.64.0": "2026-12-01T12:00:00Z",
    "1.65.0": "2026-12-01T12:00:00Z",
    "1.65.1": "2026-12-02T12:00:00Z",
    "1.65.2": "2026-12-04T12:00:00Z",
    "1.66.0": "2026-12-05T12:00:00Z",
    "1.65.3": "2026-12-06T12:00:00Z",
    "1.67.0-beta": "2026-12-06T12:00:00Z",
    "1.66.1": "2026-12-06T12:00:00Z",
    "modified": "2026-12-06T12:00:00Z",
}


class ReleasePlanTest(unittest.TestCase):
    def test_cutover_selects_the_latest_then_even_if_the_tag_run_is_delayed(self):
        self.assertEqual(
            planner.plan(PUBLISHED_AT, "2026-12-03T12:00:00Z", "push"),
            ["1.65.1"],
        )

    def test_schedule_catches_up_without_backfilling_old_versions(self):
        self.assertEqual(
            planner.plan(PUBLISHED_AT, "2026-12-03T12:00:00Z"),
            ["1.65.1", "1.65.2", "1.66.0", "1.66.1"],
        )

    def test_plus_bump_restarts_the_window_at_the_current_upstream_release(self):
        self.assertEqual(
            planner.plan(PUBLISHED_AT, "2026-12-05T12:00:00Z"),
            ["1.66.0", "1.66.1"],
        )

    def test_same_timestamp_uses_semantic_version_order(self):
        self.assertEqual(
            planner.plan(PUBLISHED_AT, "2026-12-01T12:00:00Z", "push"),
            ["1.65.0"],
        )

    def test_missing_stable_baseline_fails(self):
        with self.assertRaisesRegex(ValueError, "No stable Playwright"):
            planner.plan(PUBLISHED_AT, "2026-11-01T12:00:00Z")


if __name__ == "__main__":
    unittest.main()
