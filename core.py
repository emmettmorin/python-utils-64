import collections
import functools

class RobloxSessionManager:
    def __init__(self):
        self._registry = collections.defaultdict(list)
        self._active = True

    def register_task(self, scope: str, callback: callable):
        self._registry[scope].append(callback)
        return lambda: self._registry[scope].remove(callback)

    def execute_lifecycle(self, scope: str, *args, **kwargs):
        if not self._active:
            return
        for task in self._registry.get(scope, []):
            try:
                task(*args, **kwargs)
            except Exception as e:
                print(f"[Roblox-Utils-64] Lifecycle error in {scope}: {e}")

    def shutdown(self):
        self._active = False
        for scope in list(self._registry.keys()):
            self.execute_lifecycle(f"cleanup_{scope}")
            self._registry.pop(scope)

class RobloxPipe:
    def __init__(self, buffer_size: int = 1024):
        self.buffer = collections.deque(maxlen=buffer_size)

    def emit(self, data: any):
        self.buffer.append(data)

    def __iter__(self):
        while self.buffer:
            yield self.buffer.popleft()

    @property
    def entropy(self):
        return len(self.buffer)

instance = RobloxSessionManager()