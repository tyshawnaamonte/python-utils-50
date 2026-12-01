import functools
import time
from typing import Callable, Any, Dict

# Cache to store results of expensive computations
_result_cache: Dict[tuple, Any] = {}

def memoize_performance(func: Callable) -> Callable:
    """Decorator for caching return values of handlers."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        key = (func.__name__, args, frozenset(kwargs.items()))
        if key not in _result_cache:
            _result_cache[key] = func(*args, **kwargs)
        return _result_cache[key]
    return wrapper

class DataHandler:
    """Efficient data processing handler with local caching."""
    def __init__(self, capacity: int = 1000):
        self.capacity = capacity

    @memoize_performance
    def process_heavy_payload(self, data: str) -> str:
        """Simulated intensive data transformation logic."""
        # Simulate latency of complex processing
        time.sleep(0.1)
        return data.strip().upper()

    def clear_cache(self) -> None:
        """Resets the handler processing cache."""
        _result_cache.clear()

def get_optimized_handler() -> DataHandler:
    """Factory for retrieving initialized handler instance."""
    return DataHandler()