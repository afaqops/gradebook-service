# Code Review — `ranking.py`

Reviewed against the three rules in Section 5 of Lab 10 before modifying any code.

## Review Comments

1. **`top_student` (lines 3–9) — Zero percentage bug (Rule 1):**
   `highest` is initialized to `0.0` and compared with strict `>` (`if percentage > highest:`). If the highest score in the class is `0.0` (e.g., `{"Bilal": 0.0}`), the condition never triggers and the function returns `""` instead of `"Bilal"`. Initialize `best` and `highest` from the first entry (or use `max(marks, key=marks.get)` / `float("-inf")`).

2. **`top_student` (lines 1–9) — Empty class does not raise `ValueError` (Rule 2):**
   When `marks` is empty (`{}`), `top_student` silently returns `""` instead of raising `ValueError`. Rule 2 requires raising `ValueError` for an empty class. Check `if not marks: raise ValueError("No students in class")` first.

3. **`class_average` (lines 12–17) — Empty class raises `ZeroDivisionError` (Rule 2):**
   When `marks` is empty (`{}`), `total / len(marks)` divides by zero and raises `ZeroDivisionError` instead of `ValueError` as required by Rule 2. Check `if not marks: raise ValueError("No students in class")` before computing the average.

4. **`honour_list` (line 20) — Mutable default argument (Rule 3):**
   The parameter default `names: list[str] = []` is created once at function definition time and shared across every call that omits `names`. Calling `honour_list("Ayesha")` and then `honour_list("Bilal")` returns `["Ayesha", "Bilal"]` instead of `["Bilal"]`. Change the default to `names: list[str] | None = None` and initialize `if names is None: names = []` inside the function.

## Static Analysis Comparison (`ruff check .`)

Running `ruff check .` reported **1 error**:

```
B006 Do not use mutable data structures for argument defaults
  --> ranking.py:20:47
   |
20 | def honour_list(name: str, names: list[str] = []) -> list[str]:
   |                                               ^^
help: Replace with `None`; initialize within function
```

- **Found by `ruff`:** Only the mutable default argument bug in `honour_list` (Rule 3 / `B006`).
- **Missed by `ruff`:** The zero-score logic bug in `top_student` (Rule 1) and the missing empty-class `ValueError` checks in `top_student` and `class_average` (Rule 2). This shows why manual code review against requirements is still essential even when linters and baseline tests pass.
