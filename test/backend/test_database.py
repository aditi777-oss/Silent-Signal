import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2] / "src" / "backend"))
import database


def test_save_and_read(tmp_path):
    db = str(tmp_path / "t.db")
    database.add_barrier("Broken lift", "Block A", 23.0, 76.0, path=db)
    assert database.get_barriers(path=db)[0]["kind"] == "Broken lift"


def test_route_warning():
    near = {"lat": 23.0005, "lon": 76.0}
    far = {"lat": 23.0005, "lon": 76.01}
    found = database.barriers_near_route((23.0, 76.0), (23.001, 76.0), [near, far])
    assert found == [near]
