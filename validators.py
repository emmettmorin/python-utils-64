import re

class RobloxValidator:
    @staticmethod
    def validate_userid(uid):
        try:
            return isinstance(uid, int) and 1 <= uid <= 2**63 - 1
        except:
            return False

    @staticmethod
    def validate_asset_id(asset_id):
        pattern = r'^\d+$'
        return bool(re.match(pattern, str(asset_id)))

    @staticmethod
    def sanitize_string(text):
        # Strip non-alphanumeric to prevent injection or weird symbols
        return re.sub(r'[^a-zA-Z0-9_\s-]', '', str(text)).strip()

    @staticmethod
    def check_place_id(pid):
        return isinstance(pid, int) and pid > 0

    @staticmethod
    def hex_color_check(hex_str):
        pattern = r'^#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})$'
        return bool(re.match(pattern, hex_str))

def ensure_valid_id(data, field_type='user'):
    validator = RobloxValidator()
    dispatch = {
        'user': validator.validate_userid,
        'asset': validator.validate_asset_id,
        'place': validator.check_place_id
    }
    func = dispatch.get(field_type)
    if not func or not func(data):
        raise ValueError(f'Invalid {field_type} identifier provided: {data}')
    return True