"""Tests for demonstration cab fares, drivers and commission maths."""

import unittest

from test.project_paths import setup_imports

setup_imports()

from data.sample_drivers import (  # noqa: E402
    CAB_TYPES,
    SAMPLE_DRIVERS,
    drivers_for,
    estimate_eta,
    estimate_fare,
)


class CabTests(unittest.TestCase):
    """Check sample cab booking helpers."""

    def test_cab_categories(self):
        self.assertEqual(CAB_TYPES, ["Mini", "Sedan", "SUV", "Shared Ride"])

    def test_sample_fares_and_etas(self):
        self.assertEqual(estimate_fare("Mini"), 120)
        self.assertEqual(estimate_fare("Sedan"), 200)
        self.assertEqual(estimate_fare("SUV"), 280)
        self.assertEqual(estimate_fare("Shared Ride"), 70)
        self.assertEqual(estimate_eta("Sedan"), 8)

    def test_each_cab_type_has_a_sample_driver(self):
        for cab_type in CAB_TYPES:
            drivers = drivers_for(cab_type)
            self.assertTrue(drivers)
            self.assertTrue(all(driver["cab_type"] == cab_type for driver in drivers))
            self.assertTrue(all("Demo Driver" in driver["name"] for driver in drivers))

    def test_commission_example(self):
        fare = estimate_fare("Sedan")
        commission_percent = 10
        platform_revenue = round(fare * commission_percent / 100, 2)
        self.assertEqual(fare, 200)
        self.assertEqual(platform_revenue, 20.0)

    def test_drivers_are_demo_records(self):
        for driver in SAMPLE_DRIVERS:
            self.assertIn("Sample", driver["vehicle"])
            self.assertGreaterEqual(driver["rating"], 1)


if __name__ == "__main__":
    unittest.main()
