class RobloxAPIError(Exception):
    """Base exception for all Roblox-related interface failures."""
    def __init__(self, message, status_code=None):
        super().__init__(f"[RobloxError {status_code}] {message}")
        self.status_code = status_code

class AuthenticationError(RobloxAPIError):
    """Raised when session tokens are invalid or expired."""

class RateLimitExceeded(RobloxAPIError):
    """Triggered by excessive requests to ROBLOX endpoints."""

class GameDataFetchError(RobloxAPIError):
    """Generic catch-all for universe or place metadata failures."""

class AssetAccessDenied(RobloxAPIError):
    """Raised when the authenticated user lacks permission for an asset."""

class RobloxExceptionFactory:
    """
    Dynamic mapping for HTTP responses to specific exceptions
    to keep the main processing logic clean and decoupled.
    """
    _MAP = {
        401: AuthenticationError,
        403: AssetAccessDenied,
        429: RateLimitExceeded
    }

    @staticmethod
    def raise_for_status(status_code, message="Operation failed"):
        exception_cls = RobloxExceptionFactory._MAP.get(status_code, RobloxAPIError)
        raise exception_cls(message, status_code=status_code)