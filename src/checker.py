from dataclasses import dataclass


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
    raise NotImplementedError
