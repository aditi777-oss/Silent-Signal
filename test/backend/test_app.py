import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src" / "backend"))
from app import app

def test_places():
    assert app.test_client().get("/api/places").status_code == 200

def test_report():
    report = {"place": "Library", "issue": "Blocked path"}
    response = app.test_client().post("/api/reports", json=report)
    assert response.status_code == 201

def test_bad_report():
    response = app.test_client().post("/api/reports", json={})
    assert response.status_code == 400

if __name__ == "__main__":
    test_places()
    test_report()
    test_bad_report()
    print("All tests passed")