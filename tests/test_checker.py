from src.checker import ExpenseRequest, check_expense


def test_未知の種別は却下() -> None:
    decision = check_expense(ExpenseRequest(category="宿泊費", amount=1000))
    assert decision.approved is False
