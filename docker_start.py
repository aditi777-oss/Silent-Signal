"""Start the Streamlit app from either project layout inside Docker."""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent if HERE.name.lower() == "docker" else HERE

STREAMLIT_ARGS = [
    "streamlit",
    "run",
    "--server.port=8501",
    "--server.address=0.0.0.0",
    "--server.headless=true",
    "--browser.gatherUsageStats=false",
]


def _prepend_pythonpath(*folders: Path) -> None:
    """Put the given folders at the front of PYTHONPATH."""
    parts = [str(folder) for folder in folders]
    existing = os.environ.get("PYTHONPATH", "")
    if existing:
        parts.append(existing)
    os.environ["PYTHONPATH"] = os.pathsep.join(parts)


def main() -> None:
    """Choose the app entry file and start Streamlit."""
    local_app = ROOT / "app.py"
    if local_app.exists():
        os.chdir(ROOT)
        os.execvp("streamlit", STREAMLIT_ARGS + [str(local_app)])

    frontend = ROOT / "src" / "Frontend"
    backend = ROOT / "src" / "backend"
    github_app = backend / "app.py"
    if github_app.exists() and frontend.exists():
        _prepend_pythonpath(frontend, backend)
        os.chdir(frontend)
        os.execvp("streamlit", STREAMLIT_ARGS + [str(github_app)])

    sys.exit("Could not find app.py for the local or GitHub main layout.")


if __name__ == "__main__":
    main()
