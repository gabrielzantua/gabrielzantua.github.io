#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
destination="${1:-_site}"
bundle exec jekyll build --destination "$destination"
PYTHONDONTWRITEBYTECODE=1 uv run --locked --script tools/resume/generate-pdf.py "$destination"
