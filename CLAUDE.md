# コマンド
- 全テスト: `.venv/bin/pytest`
- 1ファイルだけ: `.venv/bin/pytest tests/test_checker.py`

# 決定事項（コードからは分からないこと）
- 経費ルールの正は `rules/expense_policy.md`。金額の上限はコードに直書きせず、モジュール先頭の定数にまとめる
- 判定できない入力（未知の種別、0以下の金額や人数）は却下にする。承認側に倒さない
- 依存パッケージは pytest・ruff・anthropic・claude-agent-sdk 以外追加しない

# 注意
- `check_expense` / `ExpenseRequest` / `Decision` の形は後の作業が依存しているので変えない
- `legacy/old_expense.py` の `judge()` は経理システムから呼ばれているので、引数と戻り値の形を変えない。飲食費の金額だけは税抜で渡される
