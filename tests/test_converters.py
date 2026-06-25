"""Tests for the converters module."""

import pytest
from src.utils.converters import (
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    km_to_miles,
    miles_to_km,
    kg_to_pounds,
    pounds_to_kg,
    liters_to_gallons,
    gallons_to_liters,
    meters_to_feet,
    feet_to_meters,
)


class TestTemperatureConversions:
    def test_celsius_to_fahrenheit_boiling(self):
        assert celsius_to_fahrenheit(100) == pytest.approx(212.0)

    def test_celsius_to_fahrenheit_freezing(self):
        assert celsius_to_fahrenheit(0) == pytest.approx(32.0)

    def test_celsius_to_fahrenheit_negative(self):
        assert celsius_to_fahrenheit(-40) == pytest.approx(-40.0)

    def test_fahrenheit_to_celsius_boiling(self):
        assert fahrenheit_to_celsius(212) == pytest.approx(100.0)

    def test_fahrenheit_to_celsius_freezing(self):
        assert fahrenheit_to_celsius(32) == pytest.approx(0.0)

    def test_fahrenheit_to_celsius_negative(self):
        assert fahrenheit_to_celsius(-40) == pytest.approx(-40.0)


class TestDistanceConversions:
    def test_km_to_miles(self):
        assert km_to_miles(1) == pytest.approx(0.621371)

    def test_km_to_miles_zero(self):
        assert km_to_miles(0) == pytest.approx(0.0)

    def test_km_to_miles_negative_raises(self):
        with pytest.raises(ValueError, match="Distance cannot be negative"):
            km_to_miles(-1)

    def test_miles_to_km(self):
        assert miles_to_km(1) == pytest.approx(1.60934)

    def test_miles_to_km_zero(self):
        assert miles_to_km(0) == pytest.approx(0.0)

    def test_miles_to_km_negative_raises(self):
        with pytest.raises(ValueError, match="Distance cannot be negative"):
            miles_to_km(-1)

    def test_meters_to_feet(self):
        assert meters_to_feet(1) == pytest.approx(3.28084)

    def test_meters_to_feet_negative_raises(self):
        with pytest.raises(ValueError, match="Length cannot be negative"):
            meters_to_feet(-1)

    def test_feet_to_meters(self):
        assert feet_to_meters(1) == pytest.approx(0.3048)

    def test_feet_to_meters_negative_raises(self):
        with pytest.raises(ValueError, match="Length cannot be negative"):
            feet_to_meters(-1)


class TestWeightConversions:
    def test_kg_to_pounds(self):
        assert kg_to_pounds(1) == pytest.approx(2.20462)

    def test_kg_to_pounds_zero(self):
        assert kg_to_pounds(0) == pytest.approx(0.0)

    def test_kg_to_pounds_negative_raises(self):
        with pytest.raises(ValueError, match="Weight cannot be negative"):
            kg_to_pounds(-1)

    def test_pounds_to_kg(self):
        assert pounds_to_kg(1) == pytest.approx(0.453592)

    def test_pounds_to_kg_negative_raises(self):
        with pytest.raises(ValueError, match="Weight cannot be negative"):
            pounds_to_kg(-1)


class TestVolumeConversions:
    def test_liters_to_gallons(self):
        assert liters_to_gallons(1) == pytest.approx(0.264172)

    def test_liters_to_gallons_negative_raises(self):
        with pytest.raises(ValueError, match="Volume cannot be negative"):
            liters_to_gallons(-1)

    def test_gallons_to_liters(self):
        assert gallons_to_liters(1) == pytest.approx(3.78541)

    def test_gallons_to_liters_negative_raises(self):
        with pytest.raises(ValueError, match="Volume cannot be negative"):
            gallons_to_liters(-1)
