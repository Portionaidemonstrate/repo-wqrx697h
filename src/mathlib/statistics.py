"""Statistical functions."""

from collections import Counter
import math
from typing import List


def mean(numbers: List[float]) -> float:
    """Calculate the arithmetic mean of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot calculate mean of an empty list")
    return sum(numbers) / len(numbers)


def median(numbers: List[float]) -> float:
    """Calculate the median of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot calculate median of an empty list")
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_numbers[mid - 1] + sorted_numbers[mid]) / 2
    return sorted_numbers[mid]


def mode(numbers: List[float]) -> float:
    """Calculate the mode of a list of numbers.

    Returns the most frequently occurring value. If there are multiple
    modes, returns the smallest one.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot calculate mode of an empty list")
    counter = Counter(numbers)
    max_count = max(counter.values())
    modes = [num for num, count in counter.items() if count == max_count]
    return min(modes)


def standard_deviation(numbers: List[float]) -> float:
    """Calculate the population standard deviation.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot calculate standard deviation of an empty list")
    avg = mean(numbers)
    variance = sum((x - avg) ** 2 for x in numbers) / len(numbers)
    return math.sqrt(variance)


def variance(numbers: List[float]) -> float:
    """Calculate the population variance.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot calculate variance of an empty list")
    avg = mean(numbers)
    return sum((x - avg) ** 2 for x in numbers) / len(numbers)


def percentile(numbers: List[float], p: float) -> float:
    """Calculate the p-th percentile of a list of numbers.

    Raises:
        ValueError: If the list is empty or p is not between 0 and 100.
    """
    if not numbers:
        raise ValueError("Cannot calculate percentile of an empty list")
    if p < 0 or p > 100:
        raise ValueError("Percentile must be between 0 and 100")
    sorted_numbers = sorted(numbers)
    index = (p / 100) * (len(sorted_numbers) - 1)
    lower = int(math.floor(index))
    upper = int(math.ceil(index))
    if lower == upper:
        return sorted_numbers[lower]
    fraction = index - lower
    return sorted_numbers[lower] * (1 - fraction) + sorted_numbers[upper] * fraction
