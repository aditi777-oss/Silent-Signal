import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src" / "backend"))
import db_features as dbf
import server

ME = {"name": "Test", "email": "t@x.com"}


class AppTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        server.DB_PATH = Path(self.folder.name) / "test.db"
        fake = patch("cab_routes.road_route", return_value=(10, 20, [(23, 77)], True))
        fake.start()
        self.addCleanup(self.folder.cleanup)
        self.addCleanup(fake.stop)

    def post(self, path, **data):
        return server.handle(path, {**ME, **data})

    def test_fare(self):
        self.assertEqual(self.post("/api/route", index=0)["fare"], 190)

    def test_book_and_commission(self):
        ride = self.post("/api/book", index=0)["ride"]
        self.post("/api/finish", ride=ride)
        db = dbf.connect(server.DB_PATH)
        self.assertEqual(dbf.money_summary(db)["commission"], 19)
        db.close()

    def test_one_wheelchair_cab(self):
        self.post("/api/book", index=0, wheelchair=True)
        with self.assertRaises(ValueError):
            self.post("/api/book", index=0, wheelchair=True)

    def test_duplicate_report(self):
        self.post("/api/report", place="AB1", issue="lift")
        with self.assertRaises(ValueError):
            self.post("/api/report", place="AB1", issue="lift")

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            self.post("/api/route", index=99)
        with self.assertRaises(ValueError):
            self.post("/api/book", index=0, email="wrong")


if __name__ == "__main__":
    unittest.main()
