#!/usr/bin/env bash
# Lance en local les memes controles que la CI.
set -euo pipefail
cd "$(dirname "$0")/.."

ruff check .
ruff format --check .
pytest -q
