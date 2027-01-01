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

import json
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date, timedelta

MIN_LOAN_DAYS = 1
DEFAULT_FINE_PER_DAY = 1.0


@dataclass(frozen=True)
class Loan:
    """A single book loan."""

    member_id: str
    book_id: str
    borrow_date: date
    due_date: date
    return_date: date | None = None
    fine_per_day: float = DEFAULT_FINE_PER_DAY


def calculate_due_date(borrow_date: date, loan_days: int) -> date:
    """Return the date the book is due.

    Raises ValueError if ``loan_days`` is not a positive whole number.
    """
    if isinstance(loan_days, bool) or not isinstance(loan_days, int):
        raise ValueError("loan_days must be a whole number")  # noqa: TRY004
    if loan_days < MIN_LOAN_DAYS:
        raise ValueError("loan_days must be positive")
    return borrow_date + timedelta(days=loan_days)


def calculate_fine(due_date: date, return_date: date, fine_per_day: float) -> float:
    """Return the fine for returning the book after the due date.

    Raises ValueError if ``fine_per_day`` is negative. No fine when the book
    is returned on or before the due date.
    """
    if isinstance(fine_per_day, bool) or not isinstance(
        fine_per_day, (int, float)
    ):
        raise ValueError("fine_per_day must be a number")  # noqa: TRY004
    if fine_per_day < 0:
        raise ValueError("fine_per_day must not be negative")
    if return_date <= due_date:
        return 0.0
    late_days = (return_date - due_date).days
    return round(late_days * fine_per_day, 2)


def is_overdue(
    due_date: date, return_date: date | None = None, today: date | None = None
) -> bool:
    """Return True if the loan is overdue."""
    if today is None:
        today = date.today()
    if return_date is not None:
        return return_date > due_date
    return today > due_date


def total_owed(loan: Loan, today: date | None = None) -> float:
    """Return the total fine owed on a loan."""
    if today is None:
        today = date.today()
    if loan.return_date is not None:
        return calculate_fine(loan.due_date, loan.return_date, loan.fine_per_day)
    return calculate_fine(loan.due_date, today, loan.fine_per_day)


def save_loan(loan: Loan, write: Callable[[str, str], None]) -> None:
    """Persist a loan as JSON through an injected ``write`` callable.

    ``write`` receives a path and a JSON string, for example ``write_file``.
    Keeping disk I/O out of this module makes it testable with a fake writer.
    """
    data = {
        "member_id": loan.member_id,
        "book_id": loan.book_id,
        "borrow_date": str(loan.borrow_date),
        "due_date": str(loan.due_date),
        "return_date": str(loan.return_date) if loan.return_date else None,
        "fine_per_day": loan.fine_per_day,
    }
    write("loan.json", json.dumps(data, indent=2) + "\n")
