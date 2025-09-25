#!/usr/bin/env python3
import requests
import json
from datetime import datetime
from collections import defaultdict

def fetch_events(url):
    response = requests.get(url)
    response.raise_for_status()
    
    content = response.text
    json_start = content.find('[')
    json_end = content.rfind(']') + 1
    json_str = content[json_start:json_end]
    
    return json.loads(json_str)

def find_sms_peaks(events, threshold=30):
    send_events = [e for e in events if e.get('event_name') == 'sent_sms']
    
    events_by_minute = defaultdict(list)
    for event in send_events:
        timestamp = datetime.fromisoformat(event['event_timestamp'])
        minute_key = timestamp.strftime('%Y-%m-%d %H:%M')
        events_by_minute[minute_key].append(event)
    
    peaks = []
    for minute, minute_events in events_by_minute.items():
        count = len(minute_events)
        if count > threshold:
            peaks.append({
                'minute': minute,
                'count': count,
                'datetime': datetime.strptime(minute, '%Y-%m-%d %H:%M')
            })
    
    peaks.sort(key=lambda x: x['datetime'])
    
    return peaks

def main():
    url = 'https://gist.githubusercontent.com/jkemp101/e445403f89fb24b9e4e431754e5cd513/raw/'
    
    print("Fetching events from gist...")
    events = fetch_events(url)
    print(f"Total events fetched: {len(events)}")
    
    send_events_count = sum(1 for e in events if e.get('event_name') == 'sent_sms')
    print(f"SMS send events: {send_events_count}")
    
    print("\nFinding peaks (> 30 SMS sends per minute)...")
    peaks = find_sms_peaks(events)
    
    if peaks:
        print(f"\nFound {len(peaks)} peak(s):\n")
        print("-" * 50)
        for i, peak in enumerate(peaks, 1):
            print(f"Peak {i}:")
            print(f"  Time: {peak['minute']}")
            print(f"  SMS Count: {peak['count']}")
            print("-" * 50)
    else:
        print("\nNo peaks found (no minutes with > 30 SMS sends)")

if __name__ == "__main__":
    main()