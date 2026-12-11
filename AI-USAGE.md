# AI Usage Declaration

## What AI generated
- Used an AI coding assistant to help write the Lab 08 characterisation tests, trace `pct()` callers, refactor `pct(state, sid)` to accept state explicitly, update `NOTES.md`, and run verification checks (`pytest`, `ruff`, `mypy`).

## What I checked
- Verified that `pytest -q` passed all existing 51 tests on `main` before branching.
- Verified that `test_report_lists_students_and_percentages_in_insertion_order` passed before and after changing `pct()`.
- Verified that every `pct()` caller in `gradebook.py`, `tests/test_pct.py`, and `tests/test_properties.py` passes `state` explicitly and `patch.object` was removed from `tests/test_properties.py`.
- Verified `pytest -q`, `ruff check .`, and `mypy gradebook.py` passed cleanly.

## What I rejected and why
- Rejected changing the existing percentage formula or HTTP response format (e.g., `"0"` for no marks) because Lab 08 requires preserving existing behaviour and only documenting possible policy changes in `NOTES.md`.
- Rejected modifying `report.py` because it is outside the scope of Lab 08.

## Lab 9: SOLID Principles in Python

### What AI generated
- Used an AI coding assistant to help implement `export.py` and `tests/test_export.py` from the Lab 09 specification, refactor `export_report` step by step (SRP, OCP, DIP), update `NOTES.md`, add unit tests for `"text"` and fake-writer injection, and prepare verification checks (`pytest`, `ruff`, `mypy`).

### What I checked
- Verified all 3 baseline tests in `tests/test_export.py` pass before refactoring and remain unchanged.
- Verified `pytest` stays green after every task, `test_text_export` fails before adding `to_text` and passes after, and `git diff --stat export.py` in Task 4 shows only insertions and no deletions.
- Verified `pytest`, `ruff check .`, and `mypy export.py tests` all pass cleanly before merging `solid` into `main`.

### What I rejected and why
- Rejected introducing an abstract `Formatter` base class with per-format subclasses because plain functions in a `FORMATTERS` dictionary satisfy Open/Closed without unnecessary abstraction layers.
- Rejected modifying the three provided tests in `tests/test_export.py` as required by the lab instructions.
