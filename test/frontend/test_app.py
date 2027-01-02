import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2] / "src" / "frontend"))
from map_view import build_map


def test_map_builds():
    m = build_map((23.0, 76.0), (23.001, 76.001), [], [])
    assert "Destination" in m.get_root().render()
