"""Tests for the statistics module."""

import pytest
from src.mathlib.statistics import (
    mean,
    median,
    mode,
    standard_deviation,
    variance,
    percentile,
)


class TestMean:
    def test_simple(self):
        assert mean([1, 2, 3, 4, 5]) == pytest.approx(3.0)

    def test_single_element(self):
        assert mean([5]) == pytest.approx(5.0)

    def test_negative_numbers(self):
        assert mean([-1, -2, -3]) == pytest.approx(-2.0)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="Cannot calculate mean of an empty list"):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 3, 5]) == pytest.approx(3.0)

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == pytest.approx(2.5)

    def test_single_element(self):
        assert median([7]) == pytest.approx(7.0)

    def test_unsorted_input(self):
        assert median([5, 1, 3]) == pytest.approx(3.0)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="Cannot calculate median of an empty list"):
            median([])


class TestMode:
    def test_single_mode(self):
        assert mode([1, 2, 2, 3]) == 2

    def test_multiple_modes_returns_smallest(self):
        assert mode([1, 1, 2, 2, 3]) == 1

    def test_all_same(self):
        assert mode([5, 5, 5]) == 5

    def test_single_element(self):
        assert mode([42]) == 42

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="Cannot calculate mode of an empty list"):
            mode([])


class TestStandardDeviation:
    def test_simple(self):
        assert standard_deviation([2, 4, 4, 4, 5, 5, 7, 9]) == pytest.approx(2.0)

    def test_all_same(self):
        assert standard_deviation([5, 5, 5]) == pytest.approx(0.0)

    def test_two_elements(self):
        assert standard_deviation([0, 10]) == pytest.approx(5.0)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="Cannot calculate standard deviation"):
            standard_deviation([])


class TestVariance:
    def test_simple(self):
        assert variance([2, 4, 4, 4, 5, 5, 7, 9]) == pytest.approx(4.0)

    def test_all_same(self):
        assert variance([5, 5, 5]) == pytest.approx(0.0)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="Cannot calculate variance"):
            variance([])


class TestPercentile:
    def test_50th_percentile(self):
        assert percentile([1, 2, 3, 4, 5], 50) == pytest.approx(3.0)

    def test_0th_percentile(self):
        assert percentile([1, 2, 3, 4, 5], 0) == pytest.approx(1.0)

    def test_100th_percentile(self):
        assert percentile([1, 2, 3, 4, 5], 100) == pytest.approx(5.0)

    def test_25th_percentile(self):
        assert percentile([1, 2, 3, 4, 5], 25) == pytest.approx(2.0)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="Cannot calculate percentile"):
            percentile([], 50)

    def test_invalid_percentile_low(self):
        with pytest.raises(ValueError, match="Percentile must be between 0 and 100"):
            percentile([1, 2, 3], -1)

    def test_invalid_percentile_high(self):
        with pytest.raises(ValueError, match="Percentile must be between 0 and 100"):
            percentile([1, 2, 3], 101)

    def test_interpolation(self):
        # 33rd percentile of [10, 20, 30] requires interpolation between indices
        result = percentile([10, 20, 30], 33)
        assert result == pytest.approx(10 * (1 - 0.66) + 20 * 0.66)

    def test_single_element(self):
        assert percentile([42], 50) == pytest.approx(42.0)
