import pytest

from src.checker import ExpenseRequest, check_expense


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
    ],
)
def test_仕様のテストケース(req: ExpenseRequest, expected: bool) -> None:
    assert check_expense(req).approved is expected
