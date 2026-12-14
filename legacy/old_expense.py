"""旧・経費判定モジュール（2019年作成）

経理システムから judge() が呼ばれている。仕様書は残っていない。
"""

import csv
import datetime

from src.checker import ExpenseRequest, check_expense

# 種別コード（経理システム側と合わせてある）
KIND_TRANSPORT = 1
KIND_MEAL = 2
KIND_BOOK = 3

KIND_TO_CATEGORY = {KIND_TRANSPORT: "交通費", KIND_MEAL: "飲食費", KIND_BOOK: "書籍"}


def _month_key(d):
    # 申請日の月で集計する。
    # 以前は「支払いは翌日処理」として翌日の月で集計していたため、
    # 月末の申請がその月の上限に数えられず、翌月の枠を使っていた。
    return d.strftime("%Y-%m")


def _to_tax_included(price):
    # 税抜 → 税込（端数切り捨て）。浮動小数点を使わず整数で計算する。
    # 以前は price * 1.1 で計算していたため、ちょうど上限の金額が
    # 5000.000000000001 のようになり、却下されることがあった。
    return price * 110 // 100


def judge(
    kind,
    price,
    people=1,
    approved=False,
    receipt=False,
    tech=False,
    date=None,
    history=None,
):
    """申請を判定して (OKかどうか, 理由) を返す。判定は src.checker に任せる。

    price: 交通費・書籍は税込、飲食費は税抜（経理システムの都合）
    history: 書籍の補助実績 {"YYYY-MM": 合計額}。社員ごとに呼び出し側が渡す。
             以前は省略時に共有の {} が使われ、別の呼び出しの実績が合算されていた。
    """
    if date is None:
        date = datetime.date.today()
    if history is None:
        history = {}
    category = KIND_TO_CATEGORY.get(kind)
    if category is None:
        return False, "種別不明"

    key = _month_key(date)
    decision = check_expense(
        ExpenseRequest(
            category,
            _to_tax_included(price) if kind == KIND_MEAL else price,
            people=people if kind == KIND_MEAL else 1,
            pre_approved=approved,
            has_receipt=receipt,
            is_technical_book=tech,
            monthly_book_total=history.get(key, 0) if kind == KIND_BOOK else 0,
        )
    )
    if decision.approved and kind == KIND_BOOK:
        history[key] = history.get(key, 0) + price
    return decision.approved, decision.reason


def judge_csv(path):
    """経理システムが出力する CSV（kind,price,people,approved,receipt,tech,date）を
    まとめて判定する。結果は (行番号, OK, メッセージ) のリスト。"""
    results = []
    with open(path, encoding="utf-8") as f:
        for i, row in enumerate(csv.DictReader(f), start=2):
            ok, msg = judge(
                int(row["kind"]),
                int(row["price"]),
                people=int(row.get("people") or 1),
                approved=row.get("approved") == "1",
                receipt=row.get("receipt") == "1",
                tech=row.get("tech") == "1",
                date=datetime.date.fromisoformat(row["date"]),
            )
            results.append((i, ok, msg))
    return results


def monthly_report(history):
    for key in sorted(history):
        print(f"{key}: 書籍補助 {history[key]}円")
