# This module defines a simple client to send retail events to an Elasticsearch instance.

import requests
import json

ELASTICSEARCH_URL = "http://localhost:9200"
INDEX = "retail-events"

def send_event(event): 
    url = f"{ELASTICSEARCH_URL}/{INDEX}/_doc"
    headers = {"Content-Type": "application/json"}
    try: 
        response = requests.post(url, headers=headers, data=json.dumps(event))
        if response.status_code not in (200, 201): 
            print(f"Failed to send event: {response.text}")
        else: 
            print(f"Sent: {event['event_type']}")
    except Exception as e: 
        print(f"Error sending event: {e}")