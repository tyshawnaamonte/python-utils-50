class UtilsError(Exception):
    """Base exception for python-utils-50 library."""

class ConfigurationError(UtilsError):
    """Raised when configuration requirements are not met."""

class ValidationError(UtilsError):
    """Raised when data validation fails."""

class OperationTimeout(UtilsError):
    """Raised when an operation exceeds time limits."""

def raise_if_none(value, message="Value cannot be None"):
    """Validate that a value is not None, raising ValidationError if it is."""
    if value is None:
        raise ValidationError(message)
    return value

def ensure_type(value, expected_type, name="Value"):
    """Check type of variable and raise ValidationError if incorrect."""
    if not isinstance(value, expected_type):
        raise ValidationError(f"{name} must be of type {expected_type.__name__}")
    return value

def handle_exception(e):
    """Standardize error reporting for internal operations."""
    if not isinstance(e, UtilsError):
        return UtilsError(f"Internal system error: {str(e)}")
    return e