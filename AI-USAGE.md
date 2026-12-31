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

## Lab 10: Git and Code Review

### What AI generated
- Used an AI coding assistant to help execute the Git workflow steps (branching, small commits, conflict resolution, rebasing, `git bisect`), review `ranking.py` against the three lab rules, write unit tests for edge cases and bug fixes, draft notes/answers in `NOTES.md`, and generate the Lab 10 report with terminal screenshots.

### What I checked
- Verified `pytest` passes before every commit across all branches and tasks.
- Verified the merge conflict in `result.py` combines both docstrings cleanly with all conflict markers removed.
- Verified the before-and-after `git log --oneline --graph --all` outputs for the rebase in Task 3.
- Verified `git bisect` identified the exact bad commit in `history` without inspecting `make_history.py`.
- Verified `REVIEW.md` comments cover all three rules in Section 5, ran `ruff check .` to compare static findings against manual review, and confirmed each new test failed before fixing and passed after fixing.
- Verified final checks: `pytest`, `ruff check .`, and `mypy result.py attendance.py ranking.py tests` all pass cleanly.

### What I rejected and why
- Rejected inspecting `make_history.py` directly to locate the bug, following the lab instruction to let `git bisect` find it.
- Rejected modifying `ranking.py` before recording the review findings in `REVIEW.md` and writing failing tests first.
- Rejected skipping `git bisect` or rebasing already-pushed commits.

## Lab 11: Reproducible Builds

### What AI generated
- Used an AI coding assistant to create `.gitignore`, `.gitattributes`, `pyproject.toml`, `lock.py`, `README.md`, and the Lab 11 sections of `NOTES.md`; to run `pytest`, `ruff check`, `mypy`, and `python -m build`; and to reproduce, record, and undo the dependency-drift experiment in `requirements.txt`.

### What I checked
- Verified `pytest` passes on `main` before branching to `repro`.
- Verified all tests pass after `pip install -e ".[dev]"`.
- Verified `git diff requirements.txt` is empty before and after the drift cycle.
- Verified `pytest`, `ruff check .`, and `mypy` pass before merging `repro` into `main`.

### What I rejected and why
- Rejected committing `.venv/` because virtual environments are machine-specific and regenerated from `requirements.txt`.
- Rejected pinning every dependency in `pyproject.toml`; ranges are used there while exact pins live in the committed `requirements.txt` lock file.

## Lab 12: Continuous Integration

### What AI generated
- Used an AI coding assistant to write the `.github/workflows/ci.yml` GitHub Actions workflow (Section 5 helper code), add the `ruff check .` and `mypy` quality-gate steps, set up the Python 3.11/3.12/3.13 matrix with `cache: pip`, add the CI badge to `README.md`, and draft the Lab 12 answers in `NOTES.md`.

### What I checked
- Verified `python -m pytest` passes all 69 tests locally before pushing.
- Verified `python -m ruff check .` passes cleanly locally before pushing.
- Verified `python -m mypy` passes cleanly on all source modules locally before pushing.
- Verified each push to GitHub produces a green Actions run (Tasks 1, 2, 4 and 5) and the intentionally broken push produces a red run (Task 3), then green after the fix.

### What I rejected and why
- Rejected running CI for the first time only on the server; every command was run locally first so CI is never the first to find a problem.
