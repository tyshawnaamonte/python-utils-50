class UtilsError(Exception):
    """Base exception for all python-utils-50 errors."""

class ConfigurationError(UtilsError):
    """Raised when configuration validation fails."""

class ValidationError(UtilsError):
    """Raised when input data validation fails."""

class ProcessingError(UtilsError):
    """Raised during unexpected failures in processing."""

def handle_error(err: Exception, context: str = "") -> None:
    """Standardizes exception logging across the library."""
    error_type = type(err).__name__
    message = str(err)
    print(f"[{error_type}] {context}: {message}")

def raise_if_none(value, name: str):
    """Helper to enforce non-null values."""
    if value is None:
        raise ValidationError(f"{name} cannot be None")

def assert_type(value, expected_type: type, name: str):
    """Ensures type integrity for library arguments."""
    if not isinstance(value, expected_type):
        raise ValidationError(f"{name} must be of type {expected_type.__name__}")