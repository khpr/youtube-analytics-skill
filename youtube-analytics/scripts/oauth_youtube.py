#!/usr/bin/env python3
import argparse, json
from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = [
    'https://www.googleapis.com/auth/yt-analytics.readonly',
    'https://www.googleapis.com/auth/youtube.readonly',
]

ap = argparse.ArgumentParser()
ap.add_argument('--client-secret', default='client_secret.json')
ap.add_argument('--token-out', default='var/yt/token-yt.json')
args = ap.parse_args()

flow = InstalledAppFlow.from_client_secrets_file(args.client_secret, SCOPES)
creds = flow.run_local_server(port=0, open_browser=True)

out = Path(args.token_out)
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(creds.to_json(), encoding='utf-8')
print(f'OK token saved: {out}')
