#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python -m venv .venv
.venv/bin/python -m pip install --disable-pip-version-check -r requirements.txt
.venv/bin/python -m ipykernel install --user --name python-course --display-name "Python 3.11 (課程)"
.venv/bin/python scripts/checkEnvironment.py
