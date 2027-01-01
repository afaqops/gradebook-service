"""Tests for the Library Loan Tracker (test-first)."""

from datetime import date

import pytest

# These tests are written before the `loans` module exists, so they fail on
# import. The module is implemented in the next commit.
from loans import calculate_due_date  # noqa: F401  (fails until loans.py exists)


def test_calculate_due_date_positive_days():
    due = calculate_due_date(date(2026, 1, 1), 10)
    assert due == date(2026, 1, 11)


def test_calculate_due_date_one_day_is_minimum_boundary():
    due = calculate_due_date(date(2026, 1, 1), 1)
    assert due == date(2026, 1, 2)


def test_calculate_due_date_zero_days_raises():
    with pytest.raises(ValueError, match="positive"):
        calculate_due_date(date(2026, 1, 1), 0)


def test_calculate_due_date_negative_days_raises():
    with pytest.raises(ValueError, match="positive"):
        calculate_due_date(date(2026, 1, 1), -5)


def test_calculate_due_date_bool_raises():
    with pytest.raises(ValueError, match="whole number"):
        calculate_due_date(date(2026, 1, 1), True)
