import json
import base64
import zlib
from typing import Any, Dict

def encode_roblox_data(data: Dict[str, Any]) -> str:
    """Compresses and base64 encodes dictionary for Roblox datastore transport."""
    serialized = json.dumps(data, separators=(',', ':'))
    compressed = zlib.compress(serialized.encode('utf-8'), level=9)
    return base64.b64encode(compressed).decode('utf-8')

def decode_roblox_data(encoded_str: str) -> Dict[str, Any]:
    """Decompresses and decodes Roblox datastore string payload."""
    raw_bytes = base64.b64decode(encoded_str)
    decompressed = zlib.decompress(raw_bytes)
    return json.loads(decompressed.decode('utf-8'))

class RobloxDataContainer:
    def __init__(self, key: str):
        self.key = key
        self.payload = {}

    def pack(self, data: Dict[str, Any]) -> str:
        self.payload = data
        return encode_roblox_data(data)

    def unpack(self, raw: str) -> Dict[str, Any]:
        self.payload = decode_roblox_data(raw)
        return self.payload

if __name__ == '__main__':
    container = RobloxDataContainer('PlayerData')
    sample = {'level': 50, 'items': ['sword', 'shield']}
    blob = container.pack(sample)
    print(f'Encoded payload: {blob}')