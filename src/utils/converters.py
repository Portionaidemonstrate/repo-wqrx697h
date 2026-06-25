"""Unit conversion utilities."""


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def km_to_miles(km: float) -> float:
    """Convert kilometers to miles.

    Raises:
        ValueError: If km is negative.
    """
    if km < 0:
        raise ValueError("Distance cannot be negative")
    return km * 0.621371


def miles_to_km(miles: float) -> float:
    """Convert miles to kilometers.

    Raises:
        ValueError: If miles is negative.
    """
    if miles < 0:
        raise ValueError("Distance cannot be negative")
    return miles * 1.60934


def kg_to_pounds(kg: float) -> float:
    """Convert kilograms to pounds.

    Raises:
        ValueError: If kg is negative.
    """
    if kg < 0:
        raise ValueError("Weight cannot be negative")
    return kg * 2.20462


def pounds_to_kg(pounds: float) -> float:
    """Convert pounds to kilograms.

    Raises:
        ValueError: If pounds is negative.
    """
    if pounds < 0:
        raise ValueError("Weight cannot be negative")
    return pounds * 0.453592


def liters_to_gallons(liters: float) -> float:
    """Convert liters to US gallons.

    Raises:
        ValueError: If liters is negative.
    """
    if liters < 0:
        raise ValueError("Volume cannot be negative")
    return liters * 0.264172


def gallons_to_liters(gallons: float) -> float:
    """Convert US gallons to liters.

    Raises:
        ValueError: If gallons is negative.
    """
    if gallons < 0:
        raise ValueError("Volume cannot be negative")
    return gallons * 3.78541


def meters_to_feet(meters: float) -> float:
    """Convert meters to feet.

    Raises:
        ValueError: If meters is negative.
    """
    if meters < 0:
        raise ValueError("Length cannot be negative")
    return meters * 3.28084


def feet_to_meters(feet: float) -> float:
    """Convert feet to meters.

    Raises:
        ValueError: If feet is negative.
    """
    if feet < 0:
        raise ValueError("Length cannot be negative")
    return feet * 0.3048
