"""Tests for the string_utils module."""

import pytest
from src.utils.string_utils import (
    reverse_string,
    is_palindrome,
    word_count,
    capitalize_words,
    truncate,
    count_characters,
    remove_duplicates,
    snake_to_camel,
    camel_to_snake,
)


class TestReverseString:
    def test_simple(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_single_char(self):
        assert reverse_string("a") == "a"

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"


class TestIsPalindrome:
    def test_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_palindrome_with_spaces(self):
        assert is_palindrome("nurses run") is True

    def test_palindrome_case_insensitive(self):
        assert is_palindrome("Racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_empty_string(self):
        assert is_palindrome("") is True


class TestWordCount:
    def test_simple(self):
        assert word_count("hello world") == 2

    def test_empty(self):
        assert word_count("") == 0

    def test_whitespace_only(self):
        assert word_count("   ") == 0

    def test_single_word(self):
        assert word_count("hello") == 1

    def test_multiple_spaces(self):
        assert word_count("hello   world") == 2


class TestCapitalizeWords:
    def test_simple(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_all_lowercase(self):
        assert capitalize_words("the quick brown fox") == "The Quick Brown Fox"


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hello", 10) == "hello"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_custom_suffix(self):
        assert truncate("hello world", 9, suffix="~") == "hello wo~"

    def test_max_length_too_short_raises(self):
        with pytest.raises(ValueError, match="max_length must be at least"):
            truncate("hello", 2)


class TestCountCharacters:
    def test_simple(self):
        result = count_characters("hello")
        assert result == {"h": 1, "e": 1, "l": 2, "o": 1}

    def test_empty(self):
        assert count_characters("") == {}

    def test_spaces(self):
        result = count_characters("a b")
        assert result == {"a": 1, " ": 1, "b": 1}


class TestRemoveDuplicates:
    def test_with_duplicates(self):
        assert remove_duplicates("hello") == "helo"

    def test_no_duplicates(self):
        assert remove_duplicates("abc") == "abc"

    def test_empty(self):
        assert remove_duplicates("") == ""

    def test_all_same(self):
        assert remove_duplicates("aaaa") == "a"


class TestSnakeToCamel:
    def test_simple(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_multiple_words(self):
        assert snake_to_camel("this_is_a_test") == "thisIsATest"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"


class TestCamelToSnake:
    def test_simple(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_multiple_words(self):
        assert camel_to_snake("thisIsATest") == "this_is_a_test"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_starts_lowercase(self):
        assert camel_to_snake("myVariable") == "my_variable"
