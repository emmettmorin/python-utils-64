import re

class RobloxIDValidator:
    def __init__(self, patterns=None):
        self._patterns = patterns or {
            'user': r'^\d{1,12}$',
            'group': r'^\d{1,10}$',
            'asset': r'^\d{1,15}$'
        }

    def __call__(self, value, category='user'):
        pattern = self._patterns.get(category)
        if not pattern:
            return False
        return bool(re.match(pattern, str(value)))

def validate_roblox_id(identifier, scope='user'):
    validator = RobloxIDValidator()
    return validator(identifier, scope)

def sanitize_input(data):
    if isinstance(data, str):
        return re.sub(r'[^a-zA-Z0-9_\s]', '', data)
    return data

class RobloxSchema:
    def __init__(self, structure):
        self.structure = structure

    def verify(self, payload):
        return all(
            validate_roblox_id(payload.get(k), v) 
            for k, v in self.structure.items() 
            if k in payload
        )