import time
import threading
from typing import Any, Callable

class RobloxSessionManager:
    def __init__(self):
        self._tasks = {}
        self._lock = threading.Lock()

    def schedule_cleanup(self, identifier: str, callback: Callable[[], Any], delay: float = 60.0):
        with self._lock:
            if identifier in self._tasks:
                self._tasks[identifier].cancel()
            timer = threading.Timer(delay, self._execute_safe, args=(identifier, callback))
            self._tasks[identifier] = timer
            timer.start()

    def _execute_safe(self, identifier: str, callback: Callable):
        try:
            callback()
        finally:
            with self._lock:
                self._tasks.pop(identifier, None)

    def purge_all(self):
        with self._lock:
            for timer in self._tasks.values():
                timer.cancel()
            self._tasks.clear()

def format_roblox_timestamp(timestamp: float) -> str:
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(timestamp))

class RobloxIdentityMap(dict):
    def __missing__(self, key):
        self[key] = f'User_{key}_{hex(hash(key))[:6]}'
        return self[key]