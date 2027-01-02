import re
import unittest
from pathlib import Path

HTML = (Path(__file__).resolve().parents[2] / "src" / "frontend" / "index.html").read_text(encoding="utf-8")


class FrontendTests(unittest.TestCase):
    def test_controls_exist(self):
        for name in ("name", "email", "dest", "wheel", "book", "finish", "place", "issue", "report", "map"):
            self.assertIn(f'id="{name}"', HTML)

    def test_ids_used_by_script_exist(self):
        for name in re.findall(r"\$\('(\w+)'\)", HTML):
            self.assertIn(f'id="{name}"', HTML)

    def test_calls_backend(self):
        for path in ("places", "route", "book", "finish", "report"):
            self.assertIn(f"/api/{path}", HTML)

    def test_issue_types(self):
        for issue in ("lift", "ramp", "blockage"):
            self.assertIn(f"<option>{issue}</option>", HTML)

    def test_ad_is_30_seconds(self):
        self.assertIn("let left = 30", HTML)

    def test_no_unsafe_html(self):
        self.assertNotIn("innerHTML", HTML)


if __name__ == "__main__":
    unittest.main()
