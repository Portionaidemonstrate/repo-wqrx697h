"""Validation utility functions."""

from typing import Any, List


def is_positive(value: float) -> bool:
    """Check if a value is positive."""
    return value > 0


def is_non_negative(value: float) -> bool:
    """Check if a value is non-negative (zero or positive)."""
    return value >= 0


def is_in_range(value: float, lower: float, upper: float) -> bool:
    """Check if a value is within the given range (inclusive).

    Raises:
        ValueError: If lower bound is greater than upper bound.
    """
    if lower > upper:
        raise ValueError("Lower bound cannot be greater than upper bound")
    return lower <= value <= upper


def is_non_empty(collection: Any) -> bool:
    """Check if a collection is non-empty."""
    if collection is None:
        return False
    return len(collection) > 0


def is_valid_email(email: str) -> bool:
    """Basic email validation - checks for @ symbol and domain.

    This is a simplified validator that checks basic structure.
    """
    if not email or not isinstance(email, str):
        return False
    parts = email.split("@")
    if len(parts) != 2:
        return False
    local, domain = parts
    if not local or not domain:
        return False
    if "." not in domain:
        return False
    domain_parts = domain.split(".")
    if any(not part for part in domain_parts):
        return False
    return True


def is_valid_phone(phone: str) -> bool:
    """Basic phone number validation.

    Accepts formats: +1234567890, 123-456-7890, (123) 456-7890, 1234567890
    """
    if not phone or not isinstance(phone, str):
        return False
    cleaned = phone.replace("-", "").replace(" ", "").replace("(", "").replace(")", "").replace("+", "")
    if not cleaned.isdigit():
        return False
    return 7 <= len(cleaned) <= 15


def is_strong_password(password: str) -> bool:
    """Check if a password meets strength requirements.

    Requirements: at least 8 characters, contains uppercase, lowercase,
    digit, and special character.
    """
    if not password or len(password) < 8:
        return False
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(not c.isalnum() for c in password)
    return has_upper and has_lower and has_digit and has_special
