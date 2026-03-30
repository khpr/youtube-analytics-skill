# youtube-analytics spec

## Scope

- OAuth scopes:
  - https://www.googleapis.com/auth/yt-analytics.readonly
  - https://www.googleapis.com/auth/youtube.readonly

## Output fields

- uploads
- views
- subscribers_gained
- estimated_revenue

## Commands

- Auth:
  - `python3 scripts/oauth_youtube.py --client-secret <path> --token-out <path>`
- Fetch:
  - `python3 scripts/fetch_yt_kpis.py --token <path> --years 2024,2025`

## Common failures

- `FileNotFoundError client_secret.json`: wrong file path/filename.
- `access_denied` or admin policy: workspace/domain OAuth restrictions.
- `No channel found`: authorized account has no YouTube channel.
