import functools
import logging
from typing import Any, Callable, TypeVar, ParamSpec

P = ParamSpec('P')
R = TypeVar('R')

class RobloxDataError(Exception):
    """Custom error for Roblox API or data oddities."""
    pass

def robust_processor(func: Callable[P, R]) -> Callable[P, R | None]:
    """Decorator for catching Roblox-specific edge case failures."""
    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R | None:
        try:
            return func(*args, **kwargs)
        except (KeyError, TypeError, ValueError) as e:
            logging.warning(f"Roblox data malformation in {func.__name__}: {e}")
            return None
        except Exception as e:
            logging.error(f"Critical runtime failure in {func.__name__}: {type(e).__name__}")
            raise RobloxDataError(f"Processing failed: {e}") from e
    return wrapper

@robust_processor
def safe_extract(data: dict, keys: list[str]) -> Any:
    """Deep extraction with graceful failure for missing keys."""
    current = data
    for key in keys:
        if not isinstance(current, dict) or key not in current:
            raise KeyError(f"Key {key} not present in structure")
        current = current[key]
    return current

def validate_roblox_id(id_val: Any) -> int:
    """Coercion logic for quirky numeric Roblox IDs."""
    try:
        candidate = int(id_val)
        if candidate <= 0:
            raise ValueError("Non-positive ID")
        return candidate
    except (TypeError, ValueError):
        logging.error(f"Invalid ID encountered: {id_val}")
        return 0