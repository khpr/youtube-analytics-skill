#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
python3 -m py_compile "$ROOT/scripts/oauth_youtube.py" "$ROOT/scripts/fetch_yt_kpis.py"
echo "OK compile"
