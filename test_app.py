# ============================================================
# test_app.py - Tests for the string utilities module
# ============================================================

from app import reverse_string, count_vowels, is_palindrome, capitalize_words


def test_reverse_string():
    assert reverse_string("hello") == "olleh"


def test_reverse_empty_string():
    assert reverse_string("") == ""


def test_count_vowels():
    assert count_vowels("hello") == 2


def test_count_vowels_no_vowels():
    assert count_vowels("xyz") == 0


def test_is_palindrome_true():
    assert is_palindrome("racecar") is True


def test_is_palindrome_false():
    assert is_palindrome("hello") is False


def test_is_palindrome_with_spaces():
    assert is_palindrome("race car") is True


def test_capitalize_words():
    assert capitalize_words("hello world") == "Hello World"
