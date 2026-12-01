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
