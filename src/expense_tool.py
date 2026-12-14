"""Messages API 版と Agent SDK 版で共通に使う、判定ツールの定義。"""

from typing import Any

from src.checker import ExpenseRequest, check_expense

MODEL = "claude-haiku-5-5"
MAX_INPUT_CHARS = 500

SYSTEM_PROMPT = """あなたは社内の経費申請の相談窓口です。
- 承認か却下かは、必ず check_expense ツールで判定し、自分で判断しないこと。
- 種別と金額が分かれば、まず check_expense ツールで判定すること。
  分からない項目は渡さなくてよい（既定値が使われる）。
- 金額は、特に断りがなければ税込として扱う。
- 種別か金額が分からないときだけ、判定せずに質問すること。
- 判定した場合、回答の最後の行は「判定：承認」か「判定：却下」のどちらかにすること。"""

TOOL_DESCRIPTION = "経費申請が社内ルールに合うかを判定する"

INPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "category": {
            "type": "string",
            "description": "交通費 / 飲食費 / 書籍 / 通信費 など",
        },
        "amount": {"type": "integer", "description": "合計金額（税込・円）"},
        "people": {
            "type": "integer",
            "description": "飲食費のときの人数。不明なら省略（1人として扱う）",
        },
        "pre_approved": {
            "type": "boolean",
            "description": "飲食費のときの、事前の部長承認の有無。不明なら省略（なしとして扱う）",
        },
        "has_receipt": {
            "type": "boolean",
            "description": "交通費のときの、領収書の有無。不明なら省略（なしとして扱う）",
        },
        "is_technical_book": {
            "type": "boolean",
            "description": "書籍のとき、技術書かどうか。不明なら省略（技術書でないとして扱う）",
        },
        "monthly_book_total": {
            "type": "integer",
            "description": "書籍のとき、今月すでに補助を受けた額。不明なら省略（0円として扱う）",
        },
    },
    "required": ["category", "amount"],
}


def run_check(args: dict[str, Any]) -> tuple[str, bool]:
    """ツールの入力を受け取って判定し、(結果の文章, エラーかどうか) を返す。"""
    try:
        decision = check_expense(ExpenseRequest(**args))
    except TypeError as e:
        return f"入力エラー：{e}", True
    result = "承認" if decision.approved else "却下"
    return f"{result}：{decision.reason}", False


def validate_question(question: str) -> None:
    if len(question) > MAX_INPUT_CHARS:
        raise ValueError(f"質問は {MAX_INPUT_CHARS} 文字以内にしてください")
