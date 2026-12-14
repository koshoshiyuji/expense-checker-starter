import pytest

from src.checker import Decision, ExpenseRequest, check_expense, format_decision


def test_未知の種別は却下() -> None:
    decision = check_expense(ExpenseRequest(category="宿泊費", amount=1000))
    assert decision.approved is False


@pytest.mark.parametrize(
    ("req", "expected"),
    [
        (ExpenseRequest("交通費", 1999), True),
        (ExpenseRequest("交通費", 2000), False),
        (ExpenseRequest("交通費", 2000, has_receipt=True), True),
        (ExpenseRequest("飲食費", 10000, people=2), True),
        (ExpenseRequest("飲食費", 10002, people=2), False),
        (ExpenseRequest("飲食費", 12000, people=2, pre_approved=True), True),
        (ExpenseRequest("飲食費", 5000, people=0), False),
        (ExpenseRequest("交通費", 0), False),
        (ExpenseRequest("書籍", 3000, is_technical_book=True), True),
        (ExpenseRequest("書籍", 3000), False),
        (
            ExpenseRequest(
                "書籍", 2000, is_technical_book=True, monthly_book_total=8000
            ),
            True,
        ),
        (
            ExpenseRequest(
                "書籍", 2001, is_technical_book=True, monthly_book_total=8000
            ),
            False,
        ),
        (ExpenseRequest("書籍", 0, is_technical_book=True), False),
        (ExpenseRequest("通信費", 5000), True),
        (ExpenseRequest("通信費", 5001), False),
        (ExpenseRequest("通信費", 0), False),
    ],
)
def test_仕様のテストケース(req: ExpenseRequest, expected: bool) -> None:
    assert check_expense(req).approved is expected


def test_format_decision() -> None:
    assert format_decision(Decision(True, "理由A")) == "承認：理由A"
    assert format_decision(Decision(False, "理由B")) == "却下：理由B"
