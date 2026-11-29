import base64
import zlib
import json

def pack_roblox_data(data: dict) -> str:
    """Compresses and encodes dictionary for roblox data store transport."""
    serialized = json.dumps(data).encode('utf-8')
    compressed = zlib.compress(serialized)
    return base64.b64encode(compressed).decode('utf-8')

def unpack_roblox_data(blob: str) -> dict:
    """Decodes and decompress roblox data store blob to dictionary."""
    compressed = base64.b64decode(blob)
    serialized = zlib.decompress(compressed)
    return json.loads(serialized.decode('utf-8'))

def normalize_vector(v: list) -> list:
    """Forces list of floats into specific coordinate precision."""
    return [round(float(x), 4) for x in v]

def sanitize_identifier(name: str) -> str:
    """Stripped alphanumeric cleanup for roblox object names."""
    return ''.join(c for c in name if c.isalnum() or c in ['_', '-'])

class DataSchemaEnforcer:
    def __init__(self, schema: dict):
        self.schema = schema

    def validate(self, payload: dict) -> bool:
        """Quick schema check for dictionary integrity."""
        return all(k in payload and isinstance(payload[k], self.schema[k]) for k in self.schema)