"""
Comprehensive test script for GitHub Developer Activity Analytics.
Validates data integrity, schema consistency, calculations, and chart rendering.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

import data_loader
import charts


class TestGitHubAnalytics(unittest.TestCase):

    def setUp(self):
        self.bundle = data_loader.load_all_datasets()

    def test_all_datasets_loaded(self):
        self.assertTrue(self.bundle.is_all_valid, f"Validation errors: {self.bundle.validation_errors}")
        self.assertEqual(self.bundle.total_files_loaded, 5)

    def test_row_counts(self):
        self.assertEqual(len(self.bundle.df_events), 16, "Event distribution should have 16 rows")
        self.assertEqual(len(self.bundle.df_hourly), 24, "Hourly activity should have 24 rows")
        self.assertEqual(len(self.bundle.df_repos), 15, "Top repositories should have 15 rows")
        self.assertEqual(len(self.bundle.df_actors), 10, "Top actors should have 10 rows")
        self.assertEqual(len(self.bundle.df_actions), 20, "Top actions should have 20 rows")

    def test_event_distribution_sums(self):
        total_events = self.bundle.df_events["total_events"].sum()
        self.assertEqual(total_events, 120534, f"Expected 120,534 events, got {total_events}")
        pct_sum = self.bundle.df_events["percentage"].sum()
        self.assertAlmostEqual(pct_sum, 100.0, delta=0.1, msg="Percentage sum should be 100%")

    def test_hourly_activity_sums(self):
        total_hourly = self.bundle.df_hourly["total_events"].sum()
        self.assertEqual(total_hourly, 120534, f"Hourly activity sum must be 120,534, got {total_hourly}")
        self.assertEqual(self.bundle.total_events_calculated, total_hourly)

    def test_hourly_notable_values(self):
        df_h = self.bundle.df_hourly.set_index("event_hour")
        self.assertEqual(df_h.loc["21", "total_events"], 16749, "21:00 UTC should have 16,749 events")
        self.assertEqual(df_h.loc["23", "total_events"], 13887, "23:00 UTC should have 13,887 events")
        self.assertEqual(df_h.loc["22", "total_events"], 9488, "22:00 UTC should have 9,488 events")
        self.assertEqual(df_h.loc["01", "total_events"], 2898, "01:00 UTC should have 2,898 events")

    def test_no_null_values(self):
        for name, meta in self.bundle.metadata.items():
            self.assertEqual(meta.missing_values_count, 0, f"Dataset {name} should have 0 null values")

    def test_top_actions_not_available_preserved(self):
        df_actions = self.bundle.df_actions
        push_action = df_actions[df_actions["event_type"] == "PushEvent"]
        self.assertFalse(push_action.empty)
        self.assertEqual(push_action.iloc[0]["action"], "Not Available")
        self.assertEqual(push_action.iloc[0]["total_events"], 23889)

    def test_chart_rendering(self):
        f1 = charts.create_event_distribution_bar(self.bundle.df_events)
        self.assertIsNotNone(f1)
        f1_filt = charts.create_event_distribution_bar(self.bundle.df_events, selected_events=["PushEvent", "IssuesEvent"])
        self.assertIsNotNone(f1_filt)

        f2 = charts.create_event_distribution_donut(self.bundle.df_events)
        self.assertIsNotNone(f2)

        f3 = charts.create_hourly_activity_line(self.bundle.df_hourly)
        self.assertIsNotNone(f3)

        f4 = charts.create_hourly_activity_bar(self.bundle.df_hourly)
        self.assertIsNotNone(f4)

        f5 = charts.create_top_repositories_bar(self.bundle.df_repos)
        self.assertIsNotNone(f5)

        f6 = charts.create_top_actors_bar(self.bundle.df_actors)
        self.assertIsNotNone(f6)

        f7 = charts.create_top_actions_bar(self.bundle.df_actions)
        self.assertIsNotNone(f7)
        f7_filt = charts.create_top_actions_bar(self.bundle.df_actions, selected_event_types=["PullRequestEvent"])
        self.assertIsNotNone(f7_filt)

    def test_fingerprint(self):
        fp = data_loader.get_files_fingerprint()
        self.assertIsInstance(fp, str)
        self.assertIn("event_distribution", fp)


if __name__ == "__main__":
    unittest.main()
