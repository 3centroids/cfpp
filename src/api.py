import requests
import json
import os
from datetime import datetime, timedelta

CACHE_FILE = "problems_cache.json"
CACHE_EXPIRY = timedelta(days=1)
API_URL = "https://codeforces.com/api/problemset.problems"

def is_cache_valid():
    if not os.path.exists(CACHE_FILE):
        return False
    cache_mtime = datetime.fromtimestamp(os.path.getmtime(CACHE_FILE))
    return datetime.now() - cache_mtime < CACHE_EXPIRY

def fetch_problems(force_refresh=False):
    if not force_refresh and is_cache_valid():
        with open(CACHE_FILE, "r") as f:
            return json.load(f)["result"]["problems"]
    else:
        response = requests.get(API_URL)
        data = response.json()
        with open(CACHE_FILE, "w") as f:
            json.dump(data, f)
        return data["result"]["problems"]
