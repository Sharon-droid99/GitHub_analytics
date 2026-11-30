"""
Test multi-page navigation and export flows.
"""

from __future__ import annotations

import io
import unittest
import zipfile

import pandas as pd
from streamlit.testing.v1 import AppTest

import data_loader
from views.export_center import create_zip_archive


class TestMultiPageAndExport(unittest.TestCase):

    def setUp(self):
        self.bundle = data_loader.load_all_datasets()

    def test_zip_archive_creation_csv(self):
        datasets = {
            "events": self.bundle.df_events,
            "hourly": self.bundle.df_hourly,
            "repos": self.bundle.df_repos,
            "actors": self.bundle.df_actors,
            "actions": self.bundle.df_actions,
        }
        zip_bytes = create_zip_archive(datasets, "CSV", self.bundle.metadata)
        self.assertGreater(len(zip_bytes), 0)

        # Inspect zip contents
        with zipfile.ZipFile(io.BytesIO(zip_bytes), "r") as z:
            names = z.namelist()
            self.assertIn("github_events.csv", names)
            self.assertIn("github_hourly.csv", names)
            self.assertIn("github_repos.csv", names)
            self.assertIn("github_actors.csv", names)
            self.assertIn("github_actions.csv", names)
            self.assertIn("README_METADATA.txt", names)

            # Check that events file inside zip is valid and has 16 rows
            csv_text = z.read("github_events.csv").decode("utf-8")
            df = pd.read_csv(io.StringIO(csv_text))
            self.assertEqual(len(df), 16)
            self.assertEqual(df["total_events"].sum(), 120534)

    def test_zip_archive_creation_json(self):
        datasets = {"events": self.bundle.df_events}
        zip_bytes = create_zip_archive(datasets, "JSON", self.bundle.metadata)
        with zipfile.ZipFile(io.BytesIO(zip_bytes), "r") as z:
            json_text = z.read("github_events.json").decode("utf-8")
            df = pd.read_json(io.StringIO(json_text))
            self.assertEqual(len(df), 16)

    def test_app_default_run(self):
        at = AppTest.from_file("app.py")
        at.run()
        self.assertEqual(len(at.exception), 0, f"Exceptions on app startup: {at.exception}")

    def test_app_sidebar_export_button(self):
        at = AppTest.from_file("app.py")
        at.run()
        # Find sidebar buttons
        # Button 0 is Reload, Button 1 is Open Data Export Center
        self.assertGreaterEqual(len(at.sidebar.button), 2)
        at.sidebar.button[1].click().run()
        self.assertEqual(len(at.exception), 0, f"Exception switching to Export Center: {at.exception}")


if __name__ == "__main__":
    unittest.main()
