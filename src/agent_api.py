"""Messages API を直接呼び、ツール呼び出しのループを自分で書く版。"""

import sys

import anthropic

from src.expense_tool import (
    INPUT_SCHEMA,
    MODEL,
    SYSTEM_PROMPT,
    TOOL_DESCRIPTION,
    run_check,
    validate_question,
)

MAX_TURNS = 3

TOOLS = [
    {
        "name": "check_expense",
        "description": TOOL_DESCRIPTION,
        "input_schema": INPUT_SCHEMA,
    }
]


def ask(
    question: str, client: anthropic.Anthropic | None = None
) -> tuple[str, list[str]]:
    validate_question(question)
    client = client or anthropic.Anthropic()
    messages: list[dict] = [{"role": "user", "content": question}]
    tools_used: list[str] = []

    for _ in range(MAX_TURNS):
        response = client.messages.create(
            model=MODEL,
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            tools=TOOLS,
            messages=messages,
        )
        # Claude の返答を会話の履歴に足す
        messages.append({"role": "assistant", "content": response.content})

        # ツールを使いたいと言っていなければ、これが最終的な回答
        if response.stop_reason != "tool_use":
            answer = "".join(b.text for b in response.content if b.type == "text")
            return answer, tools_used

        # ツールを実行し、結果を「ユーザーの発言」として返す
        results = []
        for block in response.content:
            if block.type == "tool_use":
                tools_used.append(block.name)
                text, is_error = run_check(block.input)
                results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": text,
                        "is_error": is_error,
                    }
                )
        messages.append({"role": "user", "content": results})

    raise RuntimeError(f"{MAX_TURNS} 回のやり取りで回答が終わりませんでした")


def main() -> None:
    question = (
        " ".join(sys.argv[1:])
        or "昨日、取引先と2人で12,000円の食事をしました。事前承認はありません。経費で落ちますか？"
    )
    answer, tools_used = ask(question)
    print(answer)
    print(f"\n（使ったツール：{tools_used}）")


if __name__ == "__main__":
    main()
