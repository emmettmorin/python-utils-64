import os
from typing import Dict, Any

class RobloxConfig:
    def __init__(self, workspace_id: str = "default"):
        self.workspace = workspace_id
        self.env_map = {
            "rbx_api_key": os.getenv("RBX_API_KEY", ""),
            "retry_limit": int(os.getenv("RBX_RETRIES", 3)),
            "timeout": float(os.getenv("RBX_TIMEOUT", 30.0))
        }

    def get(self, key: str, fallback: Any = None) -> Any:
        return self.env_map.get(key, fallback)

    def __repr__(self) -> str:
        return f"<RobloxConfig(workspace='{self.workspace}')>"

    @property
    def headers(self) -> Dict[str, str]:
        return {
            "x-api-key": self.env_map["rbx_api_key"],
            "content-type": "application/json",
            "user-agent": "python-utils-64/1.0.0"
        }

    def validate(self) -> bool:
        return len(self.env_map["rbx_api_key"]) > 0