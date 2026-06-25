"""String utility functions."""

from typing import Dict, List


def reverse_string(s: str) -> str:
    """Reverse a string."""
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome (case-insensitive, ignoring spaces)."""
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def word_count(s: str) -> int:
    """Count the number of words in a string."""
    if not s or not s.strip():
        return 0
    return len(s.split())


def capitalize_words(s: str) -> str:
    """Capitalize the first letter of each word."""
    return " ".join(word.capitalize() for word in s.split())


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """Truncate a string to max_length, appending suffix if truncated.

    Raises:
        ValueError: If max_length is less than the length of suffix.
    """
    if max_length < len(suffix):
        raise ValueError("max_length must be at least as long as suffix")
    if len(s) <= max_length:
        return s
    return s[: max_length - len(suffix)] + suffix


def count_characters(s: str) -> Dict[str, int]:
    """Count occurrences of each character in a string."""
    counts: Dict[str, int] = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1
    return counts


def remove_duplicates(s: str) -> str:
    """Remove duplicate characters from a string, preserving order."""
    seen: set = set()
    result: List[str] = []
    for char in s:
        if char not in seen:
            seen.add(char)
            result.append(char)
    return "".join(result)


def snake_to_camel(s: str) -> str:
    """Convert snake_case to camelCase."""
    components = s.split("_")
    return components[0] + "".join(x.title() for x in components[1:])


def camel_to_snake(s: str) -> str:
    """Convert camelCase to snake_case."""
    result: List[str] = []
    for i, char in enumerate(s):
        if char.isupper() and i > 0:
            result.append("_")
        result.append(char.lower())
    return "".join(result)
