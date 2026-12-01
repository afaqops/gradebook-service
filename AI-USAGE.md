# AI Usage Declaration

## What AI generated
- Used an AI coding assistant to help execute the refactoring steps in `report.py`, document the code smells in `NOTES.md`, and run verification checks (`pytest`, `ruff`, `mypy`).

## What I checked
- Verified that `tests/test_report.py` was never modified after its initial commit (`git log --oneline -- tests/test_report.py`).
- Verified that `pytest` passed all 51 tests after every refactoring step.
- Verified `ruff check .` and `mypy report.py` passed cleanly without warnings or errors.
- Reviewed each refactored function (`weighted_score`, `letter_grade`, `build_report`) and named constants (`GRADE_A`, `GRADE_B`, `GRADE_C`) to ensure behavior remained unchanged.

## What I rejected and why
- Rejected changing any test cases or adding new assertions to `tests/test_report.py` because the lab rules strictly forbid modifying the tests during refactoring.
- Rejected introducing extra abstractions or classes beyond `weighted_score` and `letter_grade` to keep the refactoring minimal, focused, and faithful to each lab task.
