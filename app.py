# ============================================================
# app.py - A string utilities module
# ============================================================
# Simple functions for string manipulation.
# Used to demonstrate a multi-job CI pipeline.
# ============================================================


def reverse_string(text):
    """Reverse a string."""
    return text[::-1]


def count_vowels(text):
    """Count the number of vowels in a string."""
    return sum(1 for char in text.lower() if char in 'aeiou')


def is_palindrome(text):
    """Check if a string is a palindrome (ignoring case and spaces)."""
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def capitalize_words(text):
    """Capitalize the first letter of each word."""
    return text.title()
