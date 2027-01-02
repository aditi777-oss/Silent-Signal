"""Tests for sample campus map data and search filters."""

import unittest

from test.project_paths import setup_imports

PATHS = setup_imports()

from data.campus_data import (  # noqa: E402
    CATEGORIES,
    SAMPLE_CAMPUS_PLACES,
    STATUSES,
    search_places,
)


REQUIRED_CATEGORIES = [
    "Academic blocks",
    "Library",
    "Laboratories",
    "Hostels",
    "Cafeteria and food courts",
    "Auditorium",
    "Sports facilities",
    "Campus entrance",
    "Parking",
    "Bus stops",
    "Cab pickup/drop-off points",
    "Ramps",
    "Staircases",
    "Elevators",
    "Accessible washrooms",
    "Wheelchair-accessible pathways",
    "Blocked pathways",
]


class CampusDataTests(unittest.TestCase):
    """Check that map sample data stays labelled and searchable."""

    def test_required_categories_exist(self):
        for category in REQUIRED_CATEGORIES:
            self.assertIn(category, CATEGORIES)

    def test_accessibility_statuses_exist(self):
        self.assertEqual(
            STATUSES,
            ["Accessible", "Partially Accessible", "Inaccessible", "Unverified"],
        )

    def test_every_place_is_a_labelled_sample(self):
        self.assertGreaterEqual(len(SAMPLE_CAMPUS_PLACES), 19)
        for place in SAMPLE_CAMPUS_PLACES:
            self.assertTrue(place["name"].startswith("Sample "))
            self.assertEqual(place["data_label"], "Sample marker")
            self.assertIn("Not verified", place["last_verified"])
            self.assertIn(place["category"], CATEGORIES)
            self.assertIn(place["status"], STATUSES)

    def test_search_finds_library(self):
        results = search_places(SAMPLE_CAMPUS_PLACES, query="Library")
        names = [place["name"] for place in results]
        self.assertIn("Sample Library", names)

    def test_category_and_status_filters(self):
        hostels = search_places(SAMPLE_CAMPUS_PLACES, category="Hostels")
        self.assertTrue(hostels)
        self.assertTrue(all(place["category"] == "Hostels" for place in hostels))

        inaccessible = search_places(SAMPLE_CAMPUS_PLACES, status="Inaccessible")
        self.assertTrue(inaccessible)
        self.assertTrue(all(place["status"] == "Inaccessible" for place in inaccessible))


if __name__ == "__main__":
    unittest.main()
