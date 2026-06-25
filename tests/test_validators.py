"""Tests for the validators module."""

import pytest
from src.utils.validators import (
    is_positive,
    is_non_negative,
    is_in_range,
    is_non_empty,
    is_valid_email,
    is_valid_phone,
    is_strong_password,
)


class TestIsPositive:
    def test_positive(self):
        assert is_positive(1) is True

    def test_zero(self):
        assert is_positive(0) is False

    def test_negative(self):
        assert is_positive(-1) is False


class TestIsNonNegative:
    def test_positive(self):
        assert is_non_negative(1) is True

    def test_zero(self):
        assert is_non_negative(0) is True

    def test_negative(self):
        assert is_non_negative(-1) is False


class TestIsInRange:
    def test_in_range(self):
        assert is_in_range(5, 1, 10) is True

    def test_at_lower_bound(self):
        assert is_in_range(1, 1, 10) is True

    def test_at_upper_bound(self):
        assert is_in_range(10, 1, 10) is True

    def test_below_range(self):
        assert is_in_range(0, 1, 10) is False

    def test_above_range(self):
        assert is_in_range(11, 1, 10) is False

    def test_invalid_bounds_raises(self):
        with pytest.raises(ValueError, match="Lower bound cannot be greater"):
            is_in_range(5, 10, 1)


class TestIsNonEmpty:
    def test_non_empty_list(self):
        assert is_non_empty([1, 2, 3]) is True

    def test_empty_list(self):
        assert is_non_empty([]) is False

    def test_none(self):
        assert is_non_empty(None) is False

    def test_non_empty_string(self):
        assert is_non_empty("hello") is True

    def test_empty_string(self):
        assert is_non_empty("") is False


class TestIsValidEmail:
    def test_valid_email(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_email_subdomain(self):
        assert is_valid_email("user@mail.example.com") is True

    def test_no_at_sign(self):
        assert is_valid_email("userexample.com") is False

    def test_no_domain(self):
        assert is_valid_email("user@") is False

    def test_no_local(self):
        assert is_valid_email("@example.com") is False

    def test_no_tld(self):
        assert is_valid_email("user@example") is False

    def test_empty_string(self):
        assert is_valid_email("") is False

    def test_none(self):
        assert is_valid_email(None) is False

    def test_multiple_at_signs(self):
        assert is_valid_email("user@@example.com") is False

    def test_empty_domain_parts(self):
        assert is_valid_email("user@.com") is False


class TestIsValidPhone:
    def test_simple_number(self):
        assert is_valid_phone("1234567890") is True

    def test_with_country_code(self):
        assert is_valid_phone("+1234567890") is True

    def test_with_dashes(self):
        assert is_valid_phone("123-456-7890") is True

    def test_with_parens(self):
        assert is_valid_phone("(123) 456-7890") is True

    def test_too_short(self):
        assert is_valid_phone("123456") is False

    def test_too_long(self):
        assert is_valid_phone("1234567890123456") is False

    def test_with_letters(self):
        assert is_valid_phone("123-abc-7890") is False

    def test_empty(self):
        assert is_valid_phone("") is False

    def test_none(self):
        assert is_valid_phone(None) is False


class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("Passw0rd!") is True

    def test_no_uppercase(self):
        assert is_strong_password("passw0rd!") is False

    def test_no_lowercase(self):
        assert is_strong_password("PASSW0RD!") is False

    def test_no_digit(self):
        assert is_strong_password("Password!") is False

    def test_no_special(self):
        assert is_strong_password("Passw0rd") is False

    def test_too_short(self):
        assert is_strong_password("Pa1!") is False

    def test_empty(self):
        assert is_strong_password("") is False
