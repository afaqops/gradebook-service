"""Tests for save_loan: JSON persistence through an injected writer (Extra a)."""

from datetime import date

from loans import Loan, save_loan


def _fake_writer():
    written = []

    def write(path: str, text: str) -> None:
        written.append((path, text))

    return write, written


def test_save_loan_uses_injected_writer():
    write, written = _fake_writer()
    loan = Loan("M1", "B1", date(2026, 1, 1), date(2026, 1, 11))
    save_loan(loan, write)
    assert len(written) == 1
    path, text = written[0]
    assert path == "loan.json"
    assert "M1" in text
    assert "B1" in text
    assert "2026-01-11" in text


def test_save_loan_contains_return_date_when_set():
    write, written = _fake_writer()
    loan = Loan("M1", "B1", date(2026, 1, 1), date(2026, 1, 10))
    loan_with_return = Loan(
        loan.member_id,
        loan.book_id,
        loan.borrow_date,
        loan.due_date,
        date(2026, 1, 13),
        loan.fine_per_day,
    )
    save_loan(loan_with_return, write)
    assert "2026-01-13" in written[0][1]


def test_save_loan_writer_receives_json_string():
    write, written = _fake_writer()
    save_loan(Loan("M2", "B2", date(2026, 2, 1), date(2026, 2, 10)), write)
    import json

    payload = json.loads(written[0][1])
    assert payload["member_id"] == "M2"
    assert payload["book_id"] == "B2"
