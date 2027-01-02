"""Tests for prototype reports, rewards, bookings and membership."""

import tempfile
import unittest
from pathlib import Path

from test.project_paths import setup_imports

setup_imports()

import data.database as database  # noqa: E402
from data.sample_drivers import drivers_for, estimate_eta, estimate_fare  # noqa: E402


class DatabaseTests(unittest.TestCase):
    """Use a temporary SQLite file so tests never touch the real prototype DB."""

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        database.DB_PATH = Path(self.folder.name) / "test.db"
        database.UPLOAD_DIR = Path(self.folder.name) / "uploads"
        database.init_db()

    def tearDown(self):
        self.folder.cleanup()

    def test_sample_locations_are_seeded(self):
        locations = database.get_locations()
        self.assertEqual(len(locations), 19)
        self.assertTrue(all(place["data_label"] == "Sample marker" for place in locations))

    def test_report_starts_pending_without_reward(self):
        ok, message = database.submit_report(
            "Sample Academic Block A",
            "Sample Academic Block A",
            "Broken lift",
            "Test report: the sample lift is not working.",
            "",
            "2027-01-02 22:00",
        )
        self.assertTrue(ok)
        self.assertIn("Pending", message)

        reports = database.get_reports(student_only=True)
        newest = reports[0]
        self.assertEqual(newest["status"], "Pending")
        self.assertEqual(newest["reward_issued"], 0)

        wallet = database.wallet_summary()
        self.assertEqual(wallet["approved_rewards"], 100)
        self.assertGreaterEqual(wallet["pending_rewards"], 50)

    def test_duplicate_report_is_blocked(self):
        payload = (
            "Sample Library",
            "Sample Library",
            "Damaged pathway",
            "Unique test description for duplicate check.",
            "",
            "2027-01-02 22:05",
        )
        first_ok, _ = database.submit_report(*payload)
        second_ok, second_message = database.submit_report(*payload)
        self.assertTrue(first_ok)
        self.assertFalse(second_ok)
        self.assertIn("duplicate", second_message.lower())

    def test_reward_is_issued_only_after_approval_and_only_once(self):
        database.submit_report(
            "Sample Ramp",
            "Sample Academic Block A",
            "Blocked ramp",
            "Test report used to check the approval reward.",
            "",
            "2027-01-02 22:10",
        )
        report_id = database.get_reports(student_only=True)[0]["id"]
        before = database.wallet_summary()["approved_rewards"]

        ok, _ = database.approve_report(report_id)
        self.assertTrue(ok)
        after = database.wallet_summary()["approved_rewards"]
        self.assertEqual(after, before + 50)

        second_ok, second_message = database.approve_report(report_id)
        self.assertFalse(second_ok)
        self.assertIn("already rewarded", second_message.lower())
        self.assertEqual(database.wallet_summary()["approved_rewards"], after)

    def test_rejected_report_keeps_reason_and_pays_nothing(self):
        database.submit_report(
            "Sample Hostel A",
            "Sample Hostel A",
            "Inaccessible entrance",
            "Test report used to check rejection.",
            "",
            "2027-01-02 22:15",
        )
        report_id = database.get_reports(student_only=True)[0]["id"]
        before = database.wallet_summary()["approved_rewards"]

        database.reject_report(report_id, "Photo did not show the entrance.")
        rejected = next(item for item in database.get_reports() if item["id"] == report_id)
        self.assertEqual(rejected["status"], "Rejected")
        self.assertEqual(rejected["rejection_reason"], "Photo did not show the entrance.")
        self.assertEqual(database.wallet_summary()["approved_rewards"], before)

    def test_commission_counts_only_completed_rides(self):
        driver = drivers_for("Sedan")[0]
        fare = estimate_fare("Sedan")
        database.create_booking(
            "Sample Campus Entrance",
            "Sample Hostel A",
            "Sedan",
            driver,
            fare,
            estimate_eta("Sedan"),
        )
        booking_id = database.get_bookings()[0]["id"]
        before = database.dashboard_stats()["cab_commission"]

        database.update_booking_status(booking_id, "Completed")
        after = database.dashboard_stats()["cab_commission"]
        self.assertEqual(after, before + 20.0)

    def test_membership_upgrade_records_prototype_payment(self):
        self.assertFalse(database.is_member())
        database.activate_membership()
        student = database.get_student()
        self.assertEqual(student["membership_status"], "Active")
        self.assertTrue(student["membership_renews"])
        stats = database.dashboard_stats()
        self.assertEqual(stats["active_subscriptions"], 1)
        self.assertEqual(stats["subscription_revenue"], 50)


if __name__ == "__main__":
    unittest.main()
