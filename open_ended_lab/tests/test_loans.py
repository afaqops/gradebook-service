"""Tests for the Library Loan Tracker (test-first)."""

from datetime import date, timedelta  # noqa: I001  (import order kept intentional; ruff context varies by cwd)

import pytest

from loans import (
    Loan,
    calculate_due_date,
    calculate_fine,
    is_overdue,
    total_owed,
)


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


def test_calculate_fine_on_time_no_fine():
    due = date(2026, 1, 10)
    assert calculate_fine(due, date(2026, 1, 9), 1.0) == 0.0


def test_calculate_fine_on_due_date_is_boundary_no_fine():
    due = date(2026, 1, 10)
    assert calculate_fine(due, date(2026, 1, 10), 1.0) == 0.0


def test_calculate_fine_one_day_late_is_boundary():
    due = date(2026, 1, 10)
    assert calculate_fine(due, date(2026, 1, 11), 1.0) == 1.0


@pytest.mark.parametrize(
    "late_days,fine_per_day,expected",
    [
        (0, 1.0, 0.0),      # boundary: returned on due date -> no fine
        (1, 1.0, 1.0),      # boundary: one day late
        (5, 2.0, 10.0),
        (10, 0.5, 5.0),
    ],
)
def test_calculate_fine_parametrized(late_days, fine_per_day, expected):
    due = date(2026, 1, 10)
    returned = due + timedelta(days=late_days)
    assert calculate_fine(due, returned, fine_per_day) == expected


def test_calculate_fine_negative_rate_raises():
    with pytest.raises(ValueError, match="not be negative"):
        calculate_fine(date(2026, 1, 10), date(2026, 1, 12), -1.0)


def test_calculate_fine_bool_rate_raises():
    with pytest.raises(ValueError, match="number"):
        calculate_fine(date(2026, 1, 10), date(2026, 1, 12), True)


def test_is_overdue_returned_after_due():
    assert is_overdue(date(2026, 1, 10), date(2026, 1, 12)) is True


def test_is_overdue_returned_on_due_is_boundary_not_overdue():
    assert is_overdue(date(2026, 1, 10), date(2026, 1, 10)) is False


def test_is_overdue_returned_before_due_not_overdue():
    assert is_overdue(date(2026, 1, 10), date(2026, 1, 9)) is False


def test_is_overdue_not_returned_past_due_is_overdue():
    assert is_overdue(date(2026, 1, 10), None, date(2026, 1, 12)) is True


def test_total_owed_no_fine_on_time():
    loan = Loan("M1", "B1", date(2026, 1, 1), date(2026, 1, 10))
    assert total_owed(loan, date(2026, 1, 9)) == 0.0


def test_total_owed_late_fee():
    loan = Loan("M1", "B1", date(2026, 1, 1), date(2026, 1, 10), fine_per_day=2.0)
    assert total_owed(loan, date(2026, 1, 13)) == 6.0
