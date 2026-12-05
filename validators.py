import re
from typing import Any, Dict, List, Optional, Union

EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")
URL_REGEX = re.compile(r"^https?://[^\s/$.?#].[^\s]*$", re.IGNORECASE)


def is_valid_email(email: str) -> bool:
    """Validate if a string is formatted as a standard email address.

    Args:
        email: String to be validated as an email address.

    Returns:
        True if the string matches email format, False otherwise.
    """
    if not isinstance(email, str):
        return False
    return bool(EMAIL_REGEX.match(email.strip()))


def is_valid_url(url: str) -> bool:
    """Check whether a given string is a valid HTTP or HTTPS URL.

    Args:
        url: The web URL string to validate.

    Returns:
        True if valid HTTP/HTTPS URL, False otherwise.
    """
    if not isinstance(url, str):
        return False
    return bool(URL_REGEX.match(url.strip()))


def is_in_range(
    val: Union[int, float],
    min_val: Optional[Union[int, float]] = None,
    max_val: Optional[Union[int, float]] = None
) -> bool:
    """Determine if a numeric value falls within an optional range.

    Args:
        val: The number to evaluate.
        min_val: Minimum acceptable value (inclusive), optional.
        max_val: Maximum acceptable value (inclusive), optional.

    Returns:
        True if within range bounds, False otherwise.
    """
    if min_val is not None and val < min_val:
        return False
    if max_val is not None and val > max_val:
        return False
    return True


def validate_dict_keys(data: Dict[str, Any], required_keys: List[str]) -> bool:
    """Verify that all required keys exist in the provided dictionary.

    Args:
        data: Dictionary to check.
        required_keys: List of string key names expected in data.

    Returns:
        True if all required keys are present, False otherwise.
    """
    if not isinstance(data, dict):
        return False
    return all(key in data for key in required_keys)
