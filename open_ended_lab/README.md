# Library Loan Tracker

A small tested Python module for tracking library loans and overdue fines.

A member borrows a book; the book is due after a number of days, and a late
return costs a fine for each late day.

## Setup

A new person runs these commands:

```bash
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m pytest
python -m ruff check .
python -m mypy --strict loans.py
```

(On Linux/macOS, replace the activation command with `source .venv/bin/activate`.)

## What it does

`loans.py` provides:

* `Loan` — a frozen dataclass describing one book loan.
* `calculate_due_date(borrow_date, loan_days)` — the due date.
* `calculate_fine(due_date, return_date, fine_per_day)` — the overdue fine.
* `is_overdue(due_date, return_date=None, today=None)` — whether a loan is overdue.
* `total_owed(loan, today=None)` — total fine owed on a loan.
* `save_loan(loan, write)` — save a loan as JSON through an injected writer.

Wrong input raises `ValueError` with a clear message. The logic never calls
`input()` or `print()`.
