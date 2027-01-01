# AI Usage Declaration — Open Ended Lab

## What AI generated
- Used an AI coding assistant to draft the `loans.py` module structure (Loan dataclass, `calculate_due_date`, `calculate_fine`, `is_overdue`, `total_owed`, `save_loan`), the pytest test cases, the GitHub Actions workflow, and this declaration.

## What I checked
- Verified `python -m pytest` passes all 23 tests locally before pushing.
- Verified `python -m ruff check .` passes cleanly locally before pushing.
- Verified `python -m mypy --strict loans.py` passes cleanly locally before pushing.
- Verified the refactoring commit leaves the tests unchanged and green before and after.
- Verified the GitHub Actions run for the open-ended lab is green.

## What I rejected and why
- Rejected using `TypeError` instead of `ValueError` for invalid input types: the lab specification requires `ValueError` with a clear message, so the ruff `TRY004` suggestion is intentionally suppressed with `# noqa: TRY004`.
- Rejected using `date.today()` directly in `is_overdue`/`total_owed` because it makes tests non-deterministic; an optional `today` parameter is injected instead.
