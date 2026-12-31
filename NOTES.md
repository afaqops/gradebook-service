# Lab 07: Code Smells and Refactoring

| Smell | Where | Refactoring |
| --- | --- | --- |
| Unclear names | `build_report` in `report.py` (`r`, `t`, `g`, `m`, `sum_all`, `avg`, `ag`, `text`) | Rename Variable (`student`, `score`, `grade`, `mark`, `total_score`, `average`, `average_grade`, `report`) |
| Long function | `build_report` in `report.py` (calculates weighted score, assigns letter grades, formats lines, and computes class average in one function) | Extract Function (`weighted_score(marks)`) |
| Duplicate code | `build_report` in `report.py` (two identical `if/elif/else` chains converting `t` and `avg` into letter grades `g` and `ag`) | Extract Function (`letter_grade(score)`) and call it in both places |
| Magic numbers | `build_report` in `report.py` (bare grade threshold numbers `85`, `70`, `50` repeated in both `if/elif` chains) | Named Constant (`GRADE_A = 85`, `GRADE_B = 70`, `GRADE_C = 50`) |
| String concatenation | `build_report` in `report.py` (building student and class average lines with `+` and `str(...)`) | Replace string joining with f-strings |

## Lab 06: Debugging and Regression Tests

| Bug | Cause | Fix | Test |
| --- | --- | --- | --- |
| A: Opening `/students/S1/` says not found (404) | In commit `a9c3ab9`, `self.path.split("/")[2]` was changed to `self.path.removeprefix("/students/")`, which left trailing slashes (`S1/`) and query parameters (`S1?format=json`) in the extracted ID | Parse student ID ignoring query parameters and trailing slashes: `self.path.removeprefix("/students/").split("?")[0].rstrip("/")` | `tests/test_http.py::test_get_student_handles_trailing_slash_and_query` |
| B: Re-adding assessment after disk failure says it already exists | `add_assessment` inserted the assessment into in-memory state before calling `save()`; when save raised `OSError("disk full")`, state was not rolled back | Catch exception during `save_callback()`, rollback by deleting the assessment from `state["assessments"]`, log warning, and re-raise exception | `tests/test_add_assessment.py::test_failed_save_leaves_no_trace` |
| C: Sending wrong binary file to `POST /students` gives 500 error | `json.loads(raw)` raised `UnicodeDecodeError` on non-UTF-8 byte sequence (`\x80\x81\x82`), but `_read_json` only caught `json.JSONDecodeError`. Traceback bottom line: `UnicodeDecodeError: 'utf-8' codec can't decode byte 0x80 in position 0: invalid start byte` | Catch `ValueError` in `_read_json` (which covers both `UnicodeDecodeError` and `JSONDecodeError`) and raise `ValidationError` so it returns HTTP 400 | `tests/test_http.py::test_body_that_is_not_utf8_is_a_bad_request` |

## Previous Lab Notes

### Task 2 - Failure Investigation

#### (a) GET /students/NOPE
- Result: HTTP/1.0 200 OK, {"error": "not found"}
- Problem: A missing student incorrectly returns HTTP 200 instead of 404.

#### (b) POST /students with body 5
- Result: curl: (52) Empty reply from server
- Problem: The server crashes/closes the connection instead of returning a proper 400 response.

#### (c) Invalid mark score "abc"
- Result: HTTP/1.0 200 OK, {"ok": true}
- Then GET /students/S1 -> Empty reply from server.
- Problem: The invalid score "abc" was accepted, causing subsequent calculation failure.

#### (d) Assessment total "0"
- Result: ZeroDivisionError: division by zero
- Problem: The report calculation divides by assessment total, which is zero.

#### (e) Mark for unknown assessment
- Result: Accepted without checking assessment existence.
- Problem: A mark for a non-existent assessment was incorrectly accepted.

### Lab 05 Notes
- Cycle 1 & 2 for ensure_weight_fits: validated weights sum to at most 100.
- Duplicate marks defect resolved: replacing previous mark for same student and assessment.


## Lab 08: Legacy Code — Characterisation Tests and Seams

### `pct()` Dependency Table
Note: `report.py` is outside today's task.

| Caller | Hidden dependency | Change needed |
| --- | --- | --- |
| `gradebook.py:238` (`Handler.get_student`) | `gradebook.STATE` | Pass `STATE` explicitly: `pct(STATE, sid)` |
| `gradebook.py:253` (`Handler.get_report`) | `gradebook.STATE` | Pass `STATE` explicitly: `pct(STATE, sid)` |
| `tests/test_pct.py` (`loaded` fixture) | `gradebook.STATE` patched via `loaded` | Replace `loaded` with `state` fixture and pass `gradebook.pct(state, "S1")` |
| `tests/test_properties.py` (`test_pct_never_exceeds_weight`) | `gradebook.STATE` patched via `patch.object` | Remove `patch.object` and pass local `state` directly: `gradebook.pct(state, "S1")` |

### Task 5 Observations
- **Observed `GET /report` response**: Status `200`, JSON body `[{"id": "S2", "name": "Bilal", "pct": "7.5"}, {"id": "S1", "name": "Ayesha", "pct": "0"}]` (preserves insertion order and `"0"` for a student with no marks, both before and after changing `pct()`).
- **Callers changed**:
  - `gradebook.py`: `Handler.get_student` (`pct(STATE, sid)`) and `Handler.get_report` (`pct(STATE, sid)`).
  - `tests/test_pct.py`: replaced `loaded` fixture with `state` fixture and called `gradebook.pct(state, "S1")`.
  - `tests/test_properties.py`: called `gradebook.pct(state, "S1")` directly with its local `state`.
- **Behaviour to address separately**: `pct()` returns `"0"` when a student has no marks (instead of `"0.0"` or `None`/`"N/A"`), and `Handler` routes still read from module-global `STATE` rather than an injected store.

## Lab 09: SOLID Principles in Python

### Jobs performed by `export_report` (Task 2)
Originally, `export_report` had four separate responsibilities:
1. Formatting report rows as CSV.
2. Formatting report rows as JSON.
3. Selecting the formatter by `fmt` (and raising `ValueError` for unknown formats).
4. Writing the formatted output string to a file on disk.

### SOLID Principles Applied (Task 6a)
- **Task 2 — Single Responsibility Principle (SRP):** Extracted `to_csv` and `to_json` from `export_report` so each function has one job and one reason to change.
- **Task 3 — Open/Closed Principle (OCP):** Replaced the `if/elif` chain with the `FORMATTERS` dictionary and `render()`, making dispatch extensible without modifying existing code.
- **Task 4 — Open/Closed Principle (OCP):** Added the `"text"` format (`to_text` + one `FORMATTERS` entry) using only insertions and zero deletions to existing code.
- **Task 5 — Dependency Inversion Principle (DIP):** Extracted `write_file` and injected the `write` callable into `export_report` so orchestration depends on an abstraction (callable signature) rather than concrete disk I/O.

### Why We Did Not Create an Abstract `Formatter` Class (Task 6b)
Python treats functions as first-class objects and uses duck typing, so any callable matching `(rows) -> str` works directly in `FORMATTERS` without an interface hierarchy. An abstract `Formatter` base class with single-method, stateless subclasses would add unnecessary boilerplate and over-engineering for a problem plain functions solve cleanly.

# Lab 10 notes

## Task 4: First Bad Commit (git bisect)
- **Hash:** `b8c220b49a1714e7f70d32b201fd31d9dfb3174e` (`b8c220b`)
- **Commit message:** `Tidy can_sit_exam`
- **Bug introduced:** Changed `percent >= MINIMUM` to `percent > MINIMUM` in `can_sit_exam`, causing `can_sit_exam(75)` to return `False`.

## Task 6: Reflection Answers

### (a) How is merge different from rebase?
`git merge` combines two branches while preserving both original commit histories and adding a new merge commit where the lines join. `git rebase` takes the commits from your feature branch and replays them as new commits (with new hashes) on top of the latest `main`, producing a straight, linear history without a merge commit.

### (b) Why must you not rebase pushed commits?
Rebasing rewrites commit history by creating brand-new commit hashes. If those commits have already been pushed and other teammates have pulled or built on top of them, rebasing causes their local history to diverge from the remote branch. That leads to confusing duplicate commits, painful conflicts, or broken history when someone tries to pull or force-push.

### (c) Why did the given test of `ranking.py` pass although the code had problems?
`test_normal_class()` only checked the happy path: a non-empty dictionary with positive marks (`{"Ayesha": 84.0, "Bilal": 40.0}`) and a single call to `honour_list("Ayesha")`. It never tested a class whose highest score is `0`, never tested an empty dictionary `{}`, and never called `honour_list()` a second time without passing a list. Passing tests only prove that the tested cases work—they do not prove edge cases or state-isolation rules are handled.

# Lab 11 notes

## Python and pytest versions
- Python version: `Python 3.15.2` (from `python --version`)
- pytest version: `pytest 9.2.0` (from `python -m pip list`, alongside `colorama 0.4.6`, `iniconfig 2.3.1`, `packaging 26.4`, `pip 26.2.2`, `pluggy 1.7.0`, `Pygments 2.21.1`)

### Why could a classmate who installs pytest next month get a different version?
Because we installed pytest without pinning it (`python -m pip install pytest`, no `==`), pip resolves to the latest version available on PyPI at install time; if a new pytest release is published next month, `pip install pytest` could install that newer version instead of 9.2.0.

## Task 4: rebuild and drift

After deleting `.venv`, recreating it, running `pip install -r requirements.txt`
and `python lock.py`, `git diff requirements.txt` printed nothing: the rebuilt
environment matches the lock file exactly.

Drift caused by `pip install pytest==8.0.0` followed by `python lock.py`:
```
-pytest==9.2.0
+pytest==8.0.0
```

Undone with `git checkout requirements.txt`, `pip install -r requirements.txt`,
`python lock.py`; `git diff requirements.txt` now prints nothing again.

## Task 3: locked packages

Four packages asked for in `[project.optional-dependencies] dev` of `pyproject.toml`:
- `pytest`
- `ruff`
- `mypy`
- `build`

Two packages in `requirements.txt` that I did not ask for directly (transitive dependencies):
- `iniconfig` (pulled in by `pytest`)
- `packaging` (pulled in by `build` and `pytest`)

## Task 5: wheel contents

`python -m build` produced `dist/gradebook_service-1.0.0-py3-none-any.whl`
(and the sdist). Files inside the wheel:
- `attendance.py`, `errors.py`, `export.py`, `gradebook.py`, `models.py`,
  `ranking.py`, `report.py`, `result.py`, `rules.py` (the nine `py-modules`)
- `gradebook_service-1.0.0.dist-info/{METADATA, WHEEL, top_level.txt, RECORD}`

Project files NOT inside the wheel: `tests/` (all test modules), `NOTES.md`,
`README.md`, `AI-USAGE.md`, `REVIEW.md`, `pyproject.toml`, `pytest.ini`,
`.gitignore`, `.gitattributes`, `lock.py`, `requirements.txt`, `tools/`,
`screenshots/`. With a `[tool.setuptools] py-modules` build, only the nine
declared top-level modules are packaged; everything else stays in the source
tree.

Installing that wheel into a fresh directory and running
`python -c "import result; print(result.letter(70))"` (the last of the Section 4
commands) prints `B`.

## Task 6: setup steps and finish

### (a) Range or pin — when do you use each?
Use a version range (e.g. `pytest` or `setuptools>=61` in `pyproject.toml`) while developing, so you can pick up compatible bug fixes and improvements without editing the manifest every time. Use an exact pin (e.g. `pytest==9.2.0` in `requirements.txt`) for the locked environment, so every machine and every rebuild installs identical versions and builds stay reproducible.

### (b) Why is `requirements.txt` committed but `.venv` is not?
`requirements.txt` is small, machine-independent, and the single source of truth for the environment, so it belongs in version control. `.venv` is large, machine-specific (absolute paths, compiled binaries, local state), and fully regenerable by running the setup steps, so it must not be committed (it is in `.gitignore`).

### (c) Why test the setup steps on a fresh copy?
A fresh clone contains only what is committed, so following the README there proves a newcomer can reproduce the environment and pass the tests from committed files alone. It catches missing dependencies, wrong relative paths, or steps that only work because of leftovers in your own working tree.

# Lab 12 notes

## Task 1: First workflow
- Branch: `ci` (created from `main` with `git switch -c ci`)
- Workflow file: `.github/workflows/ci.yml` (Section 5 helper code; runs `pytest` on push/pull_request on ubuntu-latest with Python 3.12)
- Run name: **CI**
- Run ID: 52971145032
- Result: **green check / success** (commit d29035e on `ci`)
- Duration: about **20 seconds** (created 2026-12-31T13:14:26Z, completed 2026-12-31T13:14:46Z; job `checks` ran 13:14:28Z–13:14:46Z, ~18 s)
- Steps and verdicts: actions/checkout@v4 (passed), actions/setup-python@v5 Python 3.12 (passed), `python -m pip install -r requirements.txt` (passed, ~8 s), `python -m pip install -e . --no-deps` (passed, ~2 s), `python -m pytest` (passed, 69 tests, ~3 s)

## Task 3: A red build
- Branch: `bad` (created from `ci` with `git switch -c bad`)
- Change: added `import os` at the top of `result.py` (unused import)
- Commit 252d628 pushed to `bad`; run 52971391506 → **red / failure**
- Failed step: `Run ruff check .`
- Error line copied from the run: `result.py:1:8: F401 'os' imported but unused`
- Earlier steps that passed: actions/checkout@v4, actions/setup-python@v5 (Python 3.12), `python -m pip install -r requirements.txt`, `python -m pip install -e . --no-deps`, `python -m pytest` (all 69 tests passed)
- Why the job is red anyway: steps run in order and the job stops at the first failed step; ruff is a quality gate, so even though all tests passed, the failed ruff gate makes the whole job red (mypy was skipped because the job already failed).
- Fix: removed the unused `import os` from `result.py`, committed and pushed (baff321) → run 52971601057 turned **green / success**. Then `git switch ci`.

## Task 4: Matrix
- Changed the `checks` job to a strategy matrix: `python-version: ["3.11", "3.12", "3.13"]`, with `python-version: ${{ matrix.python-version }}` in `actions/setup-python@v5`
- Commit 7bad0b5 pushed to `ci`; run 52971682304 → **success**, ~27 s
- The run shows **three jobs, all green**: `checks (3.11)` success, `checks (3.12)` success, `checks (3.13)` success

## Task 5: Faster, and visible
- Added `cache: pip` under `with:` of `actions/setup-python@v5` in ci.yml
- Added the CI badge to README.md: `![CI](https://github.com/afaqops/gradebook-service/actions/workflows/ci.yml/badge.svg)`
- Commit e0b40e9 pushed (first run with cache): run 52971831031 → success, ~22 s; `python -m pip install -r requirements.txt` took ≈ 5–6 s per matrix job (pip cache populated)
- `git commit --allow-empty -m "Run CI again"` + push e8926dd (second run): run 52971907860 → success; `python -m pip install -r requirements.txt` took ≈ 5–6 s per matrix job (pip cache restored)
- Both runs green; badge now renders the last run state on README.md

## Task 6: Protect main
- PR #1: `ci` -> `main` (opened). Branch protection rule set on `main`: require a pull request before merging, require status checks `checks (3.11)`, `checks (3.12)`, `checks (3.13)` to pass, enforce admins (no bypassing).
- Branch `red` with the unused `import os` pushed; PR #2 `red` -> `main` opened. Mergeable state: `blocked`; head commit checks failed (ruff F401 on result.py) — Merge button disabled. PR #2 closed **without merging** (merged=false).
- PR #1 merged when green after the Task 6 answers below were committed to `ci`.

### (a) What is a quality gate?
A quality gate is a CI step that must pass before code can progress — here `pytest`, `ruff check .` and `mypy`. A red gate means "do not merge": the job stops at the first failed step, so broken or substandard code never reaches the main branch.

### (b) What can a matrix find that one Python version cannot?
A matrix over Python 3.11, 3.12 and 3.13 can find version-specific problems that a single version misses: syntax that only runs on some versions, deprecations/removals, stdlib or dependency behavior differences, and packaging failures that appear under just one interpreter. Testing only 3.12, for example, would not catch a breakage that happens on 3.11 or 3.13.

### (c) Why protect main?
Main is the team's production-ready branch. Protection forces every change through a pull request and requires the quality-gate status checks to pass first, so main always stays green and buildable; it prevents accidental direct pushes and unreviewed or broken code from being merged (including by administrators, via enforce_admins).

## Task 2: Quality gates
- Local verification first (laptop): `python -m pytest` → 69 passed; `python -m ruff check .` → "All checks passed!"; `python -m mypy lock.py result.py attendance.py ranking.py export.py tests gradebook.py errors.py models.py report.py rules.py` → "Success: no issues found in 25 source files"
- Added two steps at the end of the `checks` job, after the tests: `ruff check .` and `mypy lock.py result.py attendance.py ranking.py export.py tests gradebook.py errors.py models.py report.py rules.py`
- Commit b9e0606 pushed to `ci`; run 52971234549 → **success**, ~23 s
- Job step verdicts: checkout (passed), setup-python Python 3.12 (passed), `pip install -r requirements.txt` (passed, ~7 s), `pip install -e . --no-deps` (passed, ~2 s), `pytest` (passed, ~3 s), `ruff check .` (passed), `mypy ...` (passed)
- Both quality gates pass on GitHub Actions as well as locally.
