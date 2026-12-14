"""旧・経費判定モジュール（2019年作成）

経理システムから judge() が呼ばれている。仕様書は残っていない。
"""

import csv
import datetime

# 種別コード（経理システム側と合わせてある）
KIND_TRANSPORT = 1
KIND_MEAL = 2
KIND_BOOK = 3

TAX_RATE = 1.1


def _month_key(d):
    # 支払いは翌日処理なので、翌日の月で集計する
    return (d + datetime.timedelta(days=1)).strftime("%Y-%m")


def judge(
    kind,
    price,
    people=1,
    approved=False,
    receipt=False,
    tech=False,
    date=None,
    history={},
):
    """申請を判定して (OKかどうか, メッセージ) を返す。

    price: 交通費・書籍は税込、飲食費は税抜（経理システムの都合）
    history: 書籍の補助実績 {"YYYY-MM": 合計額}
    """
    if date is None:
        date = datetime.date.today()
    if price <= 0:
        return False, "金額不正"

    if kind == KIND_TRANSPORT:
        if price < 2000:
            return True, "OK"
        if receipt:
            return True, "OK(領収書あり)"
        return False, "領収書なし"

    if kind == KIND_MEAL:
        if people <= 0:
            return False, "人数不正"
        per = price * TAX_RATE / people
        if per <= 5000:
            return True, "OK"
        if approved:
            return True, "OK(交際費・承認済)"
        return False, "交際費の事前承認なし"

    if kind == KIND_BOOK:
        if not tech:
            return False, "技術書以外"
        key = _month_key(date)
        used = history.get(key, 0)
        if used + price > 10000:
            return False, "月の上限超過"
        history[key] = used + price
        return True, "OK"

    return False, "種別不明"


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
