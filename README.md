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
まず、使う Python のバージョンを確認します。

```bash
python3 --version
```

**3.10 以上なら**以下の `python3.12` を `python3` に読み替えます。**3.9 以下なら**（macOS 標準の python3 など）、Homebrew などで入れた `python3.12` を使います（`python3.12 --version` で確認）。
venv は、作るときに使った Python のバージョンになります。3.9 の `python3` で作ると、activate しても中は 3.9 のままです。

```bash
git clone https://github.com/koshoshiyuji/expense-checker-starter.git expense-checker
cd expense-checker
git switch -c my-work day3-start     # Day 3 から始める場合
python3.12 -m venv .venv             # 3.10 以上の python3 なら python3 でよい
.venv/bin/python --version           # 3.10 以上と表示されることを確認
.venv/bin/pip install pytest ruff    # Day 6 では anthropic と claude-agent-sdk も
.venv/bin/pytest
```

`.venv/bin/python --version` が 3.9 以下だった場合は、`rm -rf .venv` してから、3.10 以上の Python で作り直してください。
