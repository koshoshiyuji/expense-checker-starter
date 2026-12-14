from dataclasses import dataclass

TRANSPORT_RECEIPT_THRESHOLD = 2000  # この金額以上は領収書が必要
MEAL_LIMIT_PER_PERSON = 5000  # 1人あたり。これを超えると事前承認が必要
BOOK_MONTHLY_LIMIT = 10000  # 技術書の月あたり補助上限
COMMUNICATION_LIMIT = 5000  # 通信費の1回あたり補助上限


@dataclass(frozen=True)
class ExpenseRequest:
    category: str  # "交通費" / "飲食費" / "書籍"
    amount: int  # 税込・円
    people: int = 1
    pre_approved: bool = False  # 事前の部長承認
    has_receipt: bool = False
    is_technical_book: bool = False
    monthly_book_total: int = 0  # 今月すでに補助を受けた書籍代の合計


@dataclass(frozen=True)
class Decision:
    approved: bool
    reason: str


def check_expense(req: ExpenseRequest) -> Decision:
    if req.amount <= 0:
        return Decision(False, "金額が0以下です")
    if req.people <= 0:
        return Decision(False, "人数が0以下です")
    if req.category == "交通費":
        return _check_transport(req)
    if req.category == "飲食費":
        return _check_meal(req)
    if req.category == "書籍":
        return _check_book(req)
    if req.category == "通信費":
        return _check_communication(req)
    return Decision(False, f"対応していない種別です：{req.category}")


def _check_transport(req: ExpenseRequest) -> Decision:
    if req.amount < TRANSPORT_RECEIPT_THRESHOLD:
        return Decision(True, "2,000円未満の交通費は領収書なしで精算できます")
    if req.has_receipt:
        return Decision(True, "領収書があるので精算できます")
    return Decision(False, "2,000円以上の交通費には領収書が必要です")


def _check_meal(req: ExpenseRequest) -> Decision:
    if req.amount <= MEAL_LIMIT_PER_PERSON * req.people:
        return Decision(True, "1人あたり5,000円以内の飲食費です")
    if req.pre_approved:
        return Decision(True, "交際費として事前承認済みです")
    return Decision(False, "1人あたり5,000円を超える飲食費は事前の部長承認が必要です")


def _check_book(req: ExpenseRequest) -> Decision:
    if not req.is_technical_book:
        return Decision(False, "補助の対象は技術書だけです")
    if req.monthly_book_total + req.amount <= BOOK_MONTHLY_LIMIT:
        return Decision(True, "今月の書籍補助の上限内です")
    return Decision(False, "今月の書籍補助の上限（10,000円）を超えます")


def _check_communication(req: ExpenseRequest) -> Decision:
    if req.amount <= COMMUNICATION_LIMIT:
        return Decision(True, "1回5,000円以内の通信費です")
    return Decision(False, "通信費の補助は1回5,000円までです")


def format_decision(decision: Decision) -> str:
    label = "承認" if decision.approved else "却下"
    return f"{label}：{decision.reason}"
