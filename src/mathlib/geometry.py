"""Geometry calculations."""

import math


def circle_area(radius: float) -> float:
    """Calculate the area of a circle.

    Raises:
        ValueError: If radius is negative.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return math.pi * radius ** 2


def circle_circumference(radius: float) -> float:
    """Calculate the circumference of a circle.

    Raises:
        ValueError: If radius is negative.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return 2 * math.pi * radius


def rectangle_area(length: float, width: float) -> float:
    """Calculate the area of a rectangle.

    Raises:
        ValueError: If length or width is negative.
    """
    if length < 0 or width < 0:
        raise ValueError("Length and width cannot be negative")
    return length * width


def rectangle_perimeter(length: float, width: float) -> float:
    """Calculate the perimeter of a rectangle.

    Raises:
        ValueError: If length or width is negative.
    """
    if length < 0 or width < 0:
        raise ValueError("Length and width cannot be negative")
    return 2 * (length + width)


def triangle_area(base: float, height: float) -> float:
    """Calculate the area of a triangle.

    Raises:
        ValueError: If base or height is negative.
    """
    if base < 0 or height < 0:
        raise ValueError("Base and height cannot be negative")
    return 0.5 * base * height


def sphere_volume(radius: float) -> float:
    """Calculate the volume of a sphere.

    Raises:
        ValueError: If radius is negative.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return (4 / 3) * math.pi * radius ** 3


def sphere_surface_area(radius: float) -> float:
    """Calculate the surface area of a sphere.

    Raises:
        ValueError: If radius is negative.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return 4 * math.pi * radius ** 2


def cylinder_volume(radius: float, height: float) -> float:
    """Calculate the volume of a cylinder.

    Raises:
        ValueError: If radius or height is negative.
    """
    if radius < 0 or height < 0:
        raise ValueError("Radius and height cannot be negative")
    return math.pi * radius ** 2 * height


def cone_volume(radius: float, height: float) -> float:
    """Calculate the volume of a cone.

    Raises:
        ValueError: If radius or height is negative.
    """
    if radius < 0 or height < 0:
        raise ValueError("Radius and height cannot be negative")
    return (1 / 3) * math.pi * radius ** 2 * height
