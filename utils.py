import json
import base64
import hashlib
from typing import Any, Dict

def roblox_asset_hash(data: str) -> str:
    return hashlib.sha256(data.encode()).hexdigest()

def encode_cookie(cookie: str) -> str:
    return base64.b64encode(cookie.encode()).decode('utf-8')

def decode_cookie(encoded: str) -> str:
    return base64.b64decode(encoded.encode()).decode('utf-8')

def format_roblox_payload(data: Dict[str, Any]) -> str:
    try:
        return json.dumps(data, separators=(',', ':'))
    except TypeError:
        return '{}'

def chunk_user_ids(user_ids: list, size: int = 100):
    for i in range(0, len(user_ids), size):
        yield user_ids[i:i + size]

def generate_proxy_signature(timestamp: str, secret: str) -> str:
    digest = hashlib.hmac.new(secret.encode(), timestamp.encode(), hashlib.sha256).digest()
    return base64.urlsafe_b64encode(digest).decode().rstrip('=')

class RobloxSessionError(Exception):
    pass

def validate_universe_id(universe_id: Any) -> int:
    try:
        uid = int(universe_id)
        if uid < 0:
            raise ValueError
        return uid
    except (ValueError, TypeError):
        raise RobloxSessionError(f'invalid universe id: {universe_id}')