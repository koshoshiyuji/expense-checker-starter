---
name: add-rule
description: rules/expense_policy.md に人間が追加したルールを、仕様・テスト・実装に反映する
disable-model-invocation: true
---
1. `git diff rules/` で、rules/expense_policy.md に追加・変更されたルールを確認する。差分がなければ、そう伝えて止まる。
2. ルールに曖昧な点（境界値、不正な入力、ほかのルールとの関係）があれば、実装する前に私に質問する。
3. 決まった内容を SPEC.md に追記し、テストケース一覧にも行を足す。
4. テストを先に追加し、失敗することを確認してから src/checker.py を実装する。
5. reviewer サブエージェントに、SPEC.md と照らしてレビューさせる。
6. 最後に、追加したテストの件数、pytest の出力、レビュー結果を報告する。
