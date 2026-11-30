from typing import Any, Callable, Dict, Optional, Union

class DataHandler:
    """Handles transformation of dictionary data with callback support."""

    def __init__(self, default_strategy: Optional[Callable[[Any], Any]] = None) -> None:
        self.strategy = default_strategy or (lambda x: x)

    def process_item(self, data: Dict[str, Any], key: str) -> Any:
        """Extracts and processes a value from the provided dictionary."""
        value = data.get(key)
        return self.strategy(value) if value is not None else None

    def batch_process(self, items: list[Dict[str, Any]], key: str) -> list[Any]:
        """Executes strategy over a collection of dictionary items."""
        return [self.process_item(item, key) for item in items]

    def update_strategy(self, new_strategy: Callable[[Any], Any]) -> None:
        """Updates the internal transformation logic."""
        self.strategy = new_strategy

def create_handler(strategy: Optional[Callable[[Any], Any]] = None) -> DataHandler:
    """Factory function for creating a configured DataHandler instance."""
    return DataHandler(default_strategy=strategy)