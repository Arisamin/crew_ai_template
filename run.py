"""Project runner that makes the `src/` package importable and forwards
CLI args to `crew_template.main` entrypoints.

Usage:
    python run.py

This helper ensures the `src/` directory is on `sys.path` so the package
under `src/` can be imported directly when running locally.
"""
import sys
from pathlib import Path

# Ensure the `src` directory is on sys.path so `crew_template` can be imported
ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

try:
    from crew_template.main import run as crew_run
except Exception as exc:
    print("Failed to import crew_template.main:", exc)
    raise


if __name__ == "__main__":
    # Forward CLI args to the template runner
    crew_run()
