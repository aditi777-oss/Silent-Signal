"""Locate Silent Signal source files for both project layouts.

Local layout:
    app.py, components/, views/, data/, assets/

GitHub main layout:
    src/backend/app.py, src/backend/data/
    src/frontend/components/, src/frontend/views/, src/frontend/assets/
"""

import sys
from pathlib import Path


def _project_root():
    """Return the repository root from this helper file."""
    current = Path(__file__).resolve().parent
    while current.name != "test" and current.parent != current:
        current = current.parent
    if current.name == "test":
        return current.parent
    return Path(__file__).resolve().parents[1]


def _frontend_dir(root):
    """Find the frontend service folder, including the older capitalised name."""
    for name in ("frontend", "Frontend"):
        candidate = root / "src" / name
        if candidate.exists():
            return candidate
    return None


ROOT = _project_root()


def setup_imports():
    """Add the correct source folders to sys.path and return useful paths."""
    frontend = _frontend_dir(ROOT)
    backend = ROOT / "src" / "backend"

    if frontend is not None and backend.exists():
        for folder in (frontend, backend):
            folder_text = str(folder)
            if folder_text not in sys.path:
                sys.path.insert(0, folder_text)
        return {
            "layout": "github-main",
            "root": ROOT,
            "app": backend / "app.py",
            "frontend": frontend,
            "assets": frontend / "assets",
            "reports_view": frontend / "views" / "reports.py",
            "membership_view": frontend / "views" / "membership.py",
        }

    root_text = str(ROOT)
    if root_text not in sys.path:
        sys.path.insert(0, root_text)
    return {
        "layout": "local",
        "root": ROOT,
        "app": ROOT / "app.py",
        "frontend": ROOT,
        "assets": ROOT / "assets",
        "reports_view": ROOT / "views" / "reports.py",
        "membership_view": ROOT / "views" / "membership.py",
    }
