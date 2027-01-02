"""Tests for Streamlit page files, navigation labels and sample UI rules."""

import unittest

from test.project_paths import setup_imports

PATHS = setup_imports()

from components.ad_screen import AD_SECONDS  # noqa: E402
from components.helpers import PAGE_LABELS, VALID_PAGES, status_badge_class  # noqa: E402
from views.reports import REPORT_CATEGORIES  # noqa: E402


class FrontendTests(unittest.TestCase):
    """Check that the Streamlit pages still match the product rules."""

    def test_main_navigation_pages(self):
        self.assertEqual(
            list(VALID_PAGES),
            [
                "home",
                "explore",
                "reports",
                "cabs",
                "rewards",
                "membership",
                "student",
                "admin",
                "about",
            ],
        )
        self.assertEqual(PAGE_LABELS["explore"], "Explore Campus")
        self.assertEqual(PAGE_LABELS["admin"], "Admin Dashboard")

    def test_logo_assets_exist(self):
        self.assertTrue((PATHS["assets"] / "logo.jpg").exists())
        self.assertTrue((PATHS["assets"] / "logo_icon.png").exists())
        self.assertTrue((PATHS["assets"] / "styles.css").exists())

    def test_startup_ad_lasts_30_seconds(self):
        self.assertEqual(AD_SECONDS, 30)
        ad_source = (PATHS["frontend"] / "components" / "ad_screen.py").read_text(encoding="utf-8")
        self.assertIn("Skip advertisement", ad_source)
        self.assertIn("demonstration content", ad_source)

    def test_app_routes_every_page(self):
        app_source = PATHS["app"].read_text(encoding="utf-8")
        for page in VALID_PAGES:
            self.assertIn(f'"{page}"', app_source)
        self.assertIn("render_ad_screen", app_source)

    def test_report_categories(self):
        self.assertEqual(
            REPORT_CATEGORIES,
            [
                "Broken lift",
                "Blocked ramp",
                "Blocked wheelchair pathway",
                "Damaged pathway",
                "Missing accessibility signage",
                "Inaccessible entrance",
                "Other accessibility issues",
            ],
        )

    def test_reporting_does_not_promise_instant_reward(self):
        reports_source = PATHS["reports_view"].read_text(encoding="utf-8")
        self.assertIn("Rewards are not issued on submission.", reports_source)

    def test_membership_keeps_essential_access_free(self):
        membership_source = PATHS["membership_view"].read_text(encoding="utf-8")
        self.assertIn("Essential accessibility information", membership_source)
        self.assertIn("₹50/month", membership_source)
        self.assertIn("No real payment", membership_source)

    def test_status_badge_classes(self):
        self.assertEqual(status_badge_class("Accessible"), "ss-badge-good")
        self.assertEqual(status_badge_class("Pending"), "ss-badge-warn")
        self.assertEqual(status_badge_class("Rejected"), "ss-badge-limit")
        self.assertEqual(status_badge_class("Unverified"), "ss-badge-muted")


if __name__ == "__main__":
    unittest.main()
