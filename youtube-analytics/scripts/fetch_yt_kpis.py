#!/usr/bin/env python3
import argparse, json, datetime as dt
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

ap = argparse.ArgumentParser()
ap.add_argument('--token', default='var/yt/token-yt.json')
ap.add_argument('--channel-id', required=False, default='MINE')
ap.add_argument('--years', default='2024,2025', help='Comma separated years, e.g. 2024,2025')
args = ap.parse_args()

creds = Credentials.from_authorized_user_file(args.token)
yt_analytics = build('youtubeAnalytics', 'v2', credentials=creds)
yt_data = build('youtube', 'v3', credentials=creds)

channel_id = args.channel_id
if channel_id == 'MINE':
    ch = yt_data.channels().list(part='id,snippet', mine=True).execute()
    if not ch.get('items'):
        raise SystemExit('No channel found for authorized account')
    channel_id = ch['items'][0]['id']
    channel_title = ch['items'][0]['snippet']['title']
else:
    c = yt_data.channels().list(part='snippet', id=channel_id).execute()
    channel_title = (c.get('items') or [{}])[0].get('snippet',{}).get('title','')

# uploaded videos count for each year via search (approx by publishedAfter/before)
def count_uploads(year):
    start = f'{year}-01-01T00:00:00Z'
    end = f'{year+1}-01-01T00:00:00Z'
    total = 0
    page = None
    while True:
        resp = yt_data.search().list(part='id', channelId=channel_id, type='video', maxResults=50,
                                publishedAfter=start, publishedBefore=end, pageToken=page).execute()
        total += len(resp.get('items', []))
        page = resp.get('nextPageToken')
        if not page:
            break
    return total

# analytics metrics for year

def get_metrics(year):
    start = f'{year}-01-01'
    end = f'{year}-12-31'
    resp = yt_analytics.reports().query(
        ids='channel==MINE',
        startDate=start,
        endDate=end,
        metrics='views,subscribersGained,estimatedRevenue',
    ).execute()
    rows = resp.get('rows', [[0,0,0]])
    views, subs, rev = rows[0]
    return {'year': year, 'views': int(views), 'subscribers_gained': int(subs), 'estimated_revenue': float(rev)}

years = [int(x.strip()) for x in args.years.split(',') if x.strip()]

out = {
    'channel_id': channel_id,
    'channel_title': channel_title,
    'kpis': []
}
for y in years:
    m = get_metrics(y)
    m['uploads'] = count_uploads(y)
    out['kpis'].append(m)

print(json.dumps(out, ensure_ascii=False, indent=2))
