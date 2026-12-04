from typing import Dict, Any, Union, Optional

class RobloxEngine:
    """Engine interface for interacting with Roblox data models."""

    def __init__(self, place_id: int) -> None:
        self.place_id: int = place_id
        self.registry: Dict[str, Any] = {}

    def hydrate(self, key: str, value: Union[str, int, float]) -> None:
        """Injects raw data into the local registry."""
        self.registry[key] = value

    def serialize(self, key: Optional[str] = None) -> Union[Dict[str, Any], Any]:
        """Returns registry state or specific key data."""
        if key:
            return self.registry.get(key)
        return self.registry

    def perform_rpc(self, method: str, *args: Any) -> Any:
        """Executes remote procedure call on Roblox infra."""
        call_signature: str = f"roblox_rpc:{method}"
        return {call_signature: args}

def transform_instance(data: Dict[str, Any]) -> str:
    """Converts raw dictionary to internal class string representation."""
    name: str = data.get("name", "Instance")
    class_id: int = data.get("id", 0)
    return f"<{name} ({class_id})>"

if __name__ == "__main__":
    engine: RobloxEngine = RobloxEngine(1818)
    engine.hydrate("status", "online")
    print(engine.serialize())