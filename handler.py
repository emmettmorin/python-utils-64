import base64
import json

def encode_roblox_auth(username, cookie):
    raw = f"{username}:{cookie}"
    return base64.b64encode(raw.encode()).decode('utf-8')

def parse_universe_id(data):
    try:
        return int(data.get('universeId') or data.get('placeId', 0))
    except (ValueError, AttributeError):
        return 0

def batch_process_ids(ids, chunk_size=50):
    for i in range(0, len(ids), chunk_size):
        yield ids[i:i + chunk_size]

def format_asset_payload(asset_id, name='roblox-asset'):
    return json.dumps({
        "assets": [{
            "id": asset_id,
            "name": name,
            "meta": "python-utils-64"
        }]
    })

def safe_extract_json(response_text):
    try:
        return json.loads(response_text)
    except json.JSONDecodeError:
        return {}

def sanitize_log_input(data):
    if isinstance(data, str):
        return data.replace(".ROBLOSECURITY=", "REDACTED")
    return data