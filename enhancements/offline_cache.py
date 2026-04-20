import json

CACHE_FILE = "cache.json"

def save_cache(query_id, payload):
    with open(CACHE_FILE, "w") as f:
        json.dump({query_id: payload}, f)

def load_cache(query_id):
    try:
        with open(CACHE_FILE) as f:
            data = json.load(f)
            return data.get(query_id)
    except:
        return None
