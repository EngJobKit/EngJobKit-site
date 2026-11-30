"""Run the site locally: set up .venv, build site/ and serve it.

    python serve.py                  # builds site/, opens http://127.0.0.1:8765/
    python serve.py --no-build       # serves the site/ from the last build
    python serve.py --port 9000
    python serve.py --no-browser

It needs Python 3.12 or newer, and Node 22 or newer for the build. There's nothing to set up
first: it makes .venv if there isn't one and installs practice/requirements.txt there.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VENV = ROOT / ".venv"
VENV_PYTHON = VENV / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
REQUIREMENTS = ROOT / "practice" / "requirements.txt"


def run_in_venv(argv: list[str]) -> int:
    """Run this script again with .venv's Python, making .venv first if needed."""
    if not VENV_PYTHON.exists():
        print(f"Making {VENV}", flush=True)
        venv.create(VENV, with_pip=True)
    try:
        return subprocess.call([VENV_PYTHON, __file__, *argv])
    except KeyboardInterrupt:  # Ctrl+C reaches both processes
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--no-build", action="store_true", help="serve the last build as it is")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--no-browser", action="store_true", help="don't open the browser")
    args = parser.parse_args()

    if Path(sys.prefix).resolve() != VENV:
        return run_in_venv(sys.argv[1:])

    # Quick, and needs no network, when everything is already installed.
    pip = [sys.executable, "-m", "pip", "install", "--quiet", "--disable-pip-version-check"]
    subprocess.run([*pip, "-r", REQUIREMENTS], check=True)
    import build  # build.py, which imports the packages installed above

    if not args.no_build:
        print("Building the site...", flush=True)
        build.build()
    elif not (build.SITE / "index.html").exists():
        raise SystemExit("There's no site/ to serve yet: run this once without --no-build.")
    build.practice.serve(build.SITE, args.port, not args.no_browser)
    return 0


if __name__ == "__main__":
    sys.exit(main())
