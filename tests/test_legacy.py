import datetime

from legacy.old_expense import KIND_BOOK, KIND_MEAL, KIND_TRANSPORT, judge


# --- 置き換え前から変わらない動き（特性テスト） ---
def test_交通費_2000円未満は領収書なしで承認() -> None:
    assert judge(KIND_TRANSPORT, 1999)[0] is True


def test_交通費_2000円以上は領収書が必要() -> None:
    assert judge(KIND_TRANSPORT, 2000)[0] is False
    assert judge(KIND_TRANSPORT, 2000, receipt=True)[0] is True


def test_飲食費は税抜で渡され1人5000円税込まで() -> None:
    assert judge(KIND_MEAL, 9090, people=2)[0] is True  # 税込 9,999円
    assert judge(KIND_MEAL, 9092, people=2)[0] is False  # 税込 10,001円
    assert judge(KIND_MEAL, 9092, people=2, approved=True)[0] is True


def test_書籍は技術書だけ() -> None:
    assert judge(KIND_BOOK, 3000, tech=False, history={})[0] is False


def test_未知の種別と0円は却下() -> None:
    assert judge(99, 1000)[0] is False
    assert judge(KIND_TRANSPORT, 0)[0] is False


# --- 見つかったバグの再発防止 ---
def test_ちょうど上限の飲食費が浮動小数点の誤差で却下されない() -> None:
    # 11人で税抜50,000円 = 税込55,000円 = 1人5,000円ちょうど
    assert judge(KIND_MEAL, 50000, people=11)[0] is True


def test_月末の書籍代はその月の上限に数える() -> None:
    history: dict[str, int] = {}
    jan10 = datetime.date(2026, 1, 10)
    jan31 = datetime.date(2026, 1, 31)
    assert judge(KIND_BOOK, 9000, tech=True, date=jan10, history=history)[0] is True
    assert judge(KIND_BOOK, 3000, tech=True, date=jan31, history=history)[0] is False
    assert history == {"2026-01": 9000}


def test_historyを省略しても前の呼び出しの実績が合算されない() -> None:
    march = datetime.date(2026, 3, 1)
    assert judge(KIND_BOOK, 9000, tech=True, date=march)[0] is True
    assert judge(KIND_BOOK, 3000, tech=True, date=march)[0] is True
