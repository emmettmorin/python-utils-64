import time
import functools
import logging

logger = logging.getLogger('roblox-utils')

def retry_request(max_attempts=3, delay=1.5, backoff=2):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            current_delay = delay
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        logger.error(f'Fatal request failure after {attempts} attempts: {e}')
                        raise
                    
                    logger.warning(f'Network glitch detected, retrying in {current_delay}s... ({attempts}/{max_attempts})')
                    time.sleep(current_delay)
                    current_delay *= backoff
            return None
        return wrapper
    return decorator

class NetworkHandler:
    def __init__(self, session_token: str):
        self.token = session_token

    @retry_request(max_attempts=5, delay=1)
    def fetch_place_data(self, place_id: int):
        # Simulate Roblox API interaction
        if time.time() % 3 < 1:
            raise ConnectionError('Roblox API throttled')
        return {'id': place_id, 'status': 'online', 'player_count': 42}

def execute_roblox_task(task_func, *args):
    return task_func(*args)