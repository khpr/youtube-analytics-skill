---
name: youtube-analytics
description: Fetch YouTube yearly KPI reports (uploads, views, subscribers gained, estimated revenue) via YouTube OAuth + APIs. Use when user asks for channel performance summaries (e.g., 2024/2025), YouTube Studio numbers, or one-click re-runs after initial authorization.
---

# YouTube Analytics

Use this skill to authorize once, then fetch yearly KPIs in a repeatable way.

## Run

1. Authorize (one time per Google account)
- `python3 scripts/oauth_youtube.py --client-secret /absolute/path/client_secret.json --token-out /absolute/path/token-yt.json`

2. Fetch KPIs (2024/2025)
- `python3 scripts/fetch_yt_kpis.py --token /absolute/path/token-yt.json`

## Notes

- Keep token file private.
- If OAuth scope/policy changes, re-run authorization.
- Read `references/spec.md` for fields and failure handling.
