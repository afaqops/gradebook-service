"""Library Loan Tracker.

A member borrows a book; the book is due after a number of days, and a late
return costs a fine for each late day.

Rules
-----
* ``loan_days`` must be a positive whole number.
* The due date is ``borrow_date + loan_days``.
* ``fine_per_day`` must not be negative.
* No fine is charged when the book is returned on or before the due date.
* Each late day costs ``fine_per_day``.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta


@dataclass(frozen=True)
class Loan:
    """A single book loan."""

    member_id: str
    book_id: str
    borrow_date: date
    due_date: date
    return_date: date | None = None
    fine_per_day: float = 1.0


def calculate_due_date(borrow_date: date, loan_days: int) -> date:
    """Return the date the book is due.

    Raises ValueError if ``loan_days`` is not a positive whole number.
    """
    if isinstance(loan_days, bool) or not isinstance(loan_days, int):
        raise ValueError("loan_days must be a whole number")
    if loan_days <= 0:
        raise ValueError("loan_days must be positive")
    return borrow_date + timedelta(days=loan_days)
