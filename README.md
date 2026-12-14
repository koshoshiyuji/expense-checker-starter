# expense-checker-starter

「Claude でプログラムを開発する」ハンズオンコースの練習用プロジェクトです。
教材の各 Day を、途中から始めたり、詰まったときにやり直したりするために使います。

## タグ
| タグ | 中身 |
|---|---|
| `day1-start` | Day 1 の開始時点（雛形だけ） |
| `day2-start` | Day 1 を終えた時点 |
| `day3-start` | Day 2 を終えた時点 |
| `day4-start` | Day 3 を終えた時点 |
| `day5-start` | Day 4 を終えた時点（Day 5 で使う旧システム `legacy/` を含む） |
| `day6-start` | Day 5 を終えた時点 |
| `course-complete` | Day 6 を終えた時点 |

各タグの中身は模範解答の一例です。Claude との作業の結果は人によって違うので、自分の結果と完全に同じである必要はありません。

## 使い方
```bash
git clone https://github.com/koshoshiyuji/expense-checker-starter.git expense-checker
cd expense-checker
git switch -c my-work day3-start     # Day 3 から始める場合
python3 -m venv .venv                # Python 3.10 以上
.venv/bin/pip install pytest ruff    # Day 6 では anthropic と claude-agent-sdk も
.venv/bin/pytest
```
