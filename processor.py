import logging
from typing import Any, Optional

logger = logging.getLogger(__name__)

class ProcessingError(Exception):
    """Custom exception for processor failures."""
    pass

def safe_data_processor(data: Optional[dict]) -> dict:
    """
    Processes input data with robust error handling for edge cases.
    """
    if data is None:
        logger.warning("Received null input for processing")
        return {}

    if not isinstance(data, dict):
        raise ProcessingError(f"Expected dict, got {type(data).__name__}")

    try:
        # Ensure required keys exist and handle data transformations
        result = {
            "id": data.get("id", "unknown"),
            "value": float(data.get("value", 0.0)),
            "status": "processed"
        }
    except (ValueError, TypeError) as e:
        logger.error(f"Data transformation failed: {e}")
        return {"error": "invalid_format", "id": data.get("id")}

    return result

def batch_process(items: list) -> list:
    """
    Processes a batch of items with individual error containment.
    """
    results = []
    for item in items:
        try:
            results.append(safe_data_processor(item))
        except ProcessingError as e:
            logger.error(f"Skipping malformed item: {e}")
            continue
    return results