from pathlib import Path
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


class ReadmeTests(unittest.TestCase):
    def test_active_app_versions(self):
        table = (ROOT / "README.md").read_text().split("### Deprecated")[0]
        versions = dict(re.findall(r"^\| \[?`([^`]+)`[^|]*\| `([^`]+)`", table, re.MULTILINE))
        for path in (ROOT / "charts").glob("*/Chart.yaml"):
            chart = yaml.safe_load(path.read_text())
            if chart.get("deprecated"):
                continue
            with self.subTest(chart=chart["name"]):
                self.assertEqual(versions.get(chart["name"]), chart["appVersion"])
