import pytest
from streak import longest_positive_streak

def test_empty_list():
    """Test that an empty list returns a streak of 0."""
    assert longest_positive_streak([]) == 0

def test_no_positive_numbers():
    """Test a list with no positive numbers returns a streak of 0."""
    assert longest_positive_streak([-1, -5, 0]) == 0

def test_all_positive_numbers():
    """Test a list with all positive numbers."""
    assert longest_positive_streak([1, 2, 3, 4, 5]) == 5

def test_with_multiple_streaks():
    """Test that the longest streak is chosen from multiple streaks."""
    assert longest_positive_streak([2, 3, -1, 5, 6, 7, 0, 4]) == 3

def test_zeros_and_negatives_break_streak():
    """Test that zeros and negative numbers correctly break a streak."""
    assert longest_positive_streak([1, 2, 0, 4, 5, -1, 6, 7, 8]) == 3

def test_single_element_list_positive():
    """Test a single positive element list."""
    assert longest_positive_streak([1]) == 1

def test_single_element_list_zero():
    """Test a single zero element list."""
    assert longest_positive_streak([0]) == 0

def test_single_element_list_negative():
    """Test a single negative element list."""
    assert longest_positive_streak([-5]) == 0

def test_all_same_positive_numbers():
    """Test a list of all same positive numbers."""
    assert longest_positive_streak([1, 1, 1]) == 3