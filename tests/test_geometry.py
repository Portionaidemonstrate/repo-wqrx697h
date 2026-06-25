"""Tests for the geometry module."""

import math
import pytest
from src.mathlib.geometry import (
    circle_area,
    circle_circumference,
    rectangle_area,
    rectangle_perimeter,
    triangle_area,
    sphere_volume,
    sphere_surface_area,
    cylinder_volume,
    cone_volume,
)


class TestCircle:
    def test_circle_area(self):
        assert circle_area(1) == pytest.approx(math.pi)

    def test_circle_area_zero(self):
        assert circle_area(0) == pytest.approx(0.0)

    def test_circle_area_negative_raises(self):
        with pytest.raises(ValueError, match="Radius cannot be negative"):
            circle_area(-1)

    def test_circle_circumference(self):
        assert circle_circumference(1) == pytest.approx(2 * math.pi)

    def test_circle_circumference_zero(self):
        assert circle_circumference(0) == pytest.approx(0.0)

    def test_circle_circumference_negative_raises(self):
        with pytest.raises(ValueError, match="Radius cannot be negative"):
            circle_circumference(-1)


class TestRectangle:
    def test_rectangle_area(self):
        assert rectangle_area(3, 4) == pytest.approx(12.0)

    def test_rectangle_area_zero(self):
        assert rectangle_area(0, 5) == pytest.approx(0.0)

    def test_rectangle_area_negative_raises(self):
        with pytest.raises(ValueError, match="Length and width cannot be negative"):
            rectangle_area(-1, 5)

    def test_rectangle_perimeter(self):
        assert rectangle_perimeter(3, 4) == pytest.approx(14.0)

    def test_rectangle_perimeter_square(self):
        assert rectangle_perimeter(5, 5) == pytest.approx(20.0)

    def test_rectangle_perimeter_negative_raises(self):
        with pytest.raises(ValueError, match="Length and width cannot be negative"):
            rectangle_perimeter(3, -1)


class TestTriangle:
    def test_triangle_area(self):
        assert triangle_area(6, 4) == pytest.approx(12.0)

    def test_triangle_area_zero(self):
        assert triangle_area(0, 5) == pytest.approx(0.0)

    def test_triangle_area_negative_raises(self):
        with pytest.raises(ValueError, match="Base and height cannot be negative"):
            triangle_area(-1, 5)


class TestSphere:
    def test_sphere_volume(self):
        assert sphere_volume(1) == pytest.approx((4 / 3) * math.pi)

    def test_sphere_volume_zero(self):
        assert sphere_volume(0) == pytest.approx(0.0)

    def test_sphere_volume_negative_raises(self):
        with pytest.raises(ValueError, match="Radius cannot be negative"):
            sphere_volume(-1)

    def test_sphere_surface_area(self):
        assert sphere_surface_area(1) == pytest.approx(4 * math.pi)

    def test_sphere_surface_area_negative_raises(self):
        with pytest.raises(ValueError, match="Radius cannot be negative"):
            sphere_surface_area(-1)


class TestCylinder:
    def test_cylinder_volume(self):
        assert cylinder_volume(2, 5) == pytest.approx(math.pi * 4 * 5)

    def test_cylinder_volume_zero_radius(self):
        assert cylinder_volume(0, 5) == pytest.approx(0.0)

    def test_cylinder_volume_negative_raises(self):
        with pytest.raises(ValueError, match="Radius and height cannot be negative"):
            cylinder_volume(-1, 5)


class TestCone:
    def test_cone_volume(self):
        assert cone_volume(3, 4) == pytest.approx((1 / 3) * math.pi * 9 * 4)

    def test_cone_volume_zero(self):
        assert cone_volume(0, 5) == pytest.approx(0.0)

    def test_cone_volume_negative_raises(self):
        with pytest.raises(ValueError, match="Radius and height cannot be negative"):
            cone_volume(-1, 5)
