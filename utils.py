from typing import Any, Dict, List, Optional, Union
import json
import math

def safe_get(data: Dict[str, Any], path: str, default: Any = None) -> Any:
    """Safely extract nested dictionary values using dot notation."""
    if not isinstance(data, dict) or not path:
        return default
    
    keys = path.split('.')
    current = data
    for key in keys:
        if isinstance(current, dict) and key in current:
            current = current[key]
        elif isinstance(current, (list, tuple)):
            try:
                idx = int(key)
                if 0 <= idx < len(current):
                    current = current[idx]
                else:
                    return default
            except ValueError:
                return default
        else:
            return default
    return current


def safe_divide(numerator: Union[int, float], denominator: Union[int, float], default: float = 0.0) -> float:
    """Safely divide two numbers handling division by zero and non-numeric inputs."""
    try:
        num = float(numerator)
        den = float(denominator)
        if math.isnan(num) or math.isnan(den) or math.isinf(num) or math.isinf(den):
            return default
        return num / den
    except (ZeroDivisionError, ValueError, TypeError):
        return default


def parse_json_safely(raw_str: str, default: Optional[Any] = None) -> Any:
    """Parse JSON string with fallback default on empty or invalid payload."""
    if not raw_str or not isinstance(raw_str, str):
        return default
    
    try:
        return json.loads(raw_str)
    except (json.JSONDecodeError, TypeError):
        return default


def truncate_string(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate string safely handling negative lengths and invalid types."""
    if not isinstance(text, str):
        return ""
    if not isinstance(max_length, int) or max_length <= 0:
        return ""
    if len(text) <= max_length:
        return text
    
    effective_max = max(0, max_length - len(suffix))
    return text[:effective_max] + suffix
