"""Agent SDK 版。ツール呼び出しのループは SDK が受け持つ。"""

import asyncio
import sys
from typing import Any

from claude_agent_sdk import (
    AssistantMessage,
    ClaudeAgentOptions,
    TextBlock,
    ToolUseBlock,
    create_sdk_mcp_server,
    query,
    tool,
)

from src.expense_tool import (
    INPUT_SCHEMA,
    MODEL,
    SYSTEM_PROMPT,
    TOOL_DESCRIPTION,
    run_check,
    validate_question,
)

TOOL_NAME = "mcp__policy__check_expense"


@tool("check_expense", TOOL_DESCRIPTION, INPUT_SCHEMA)
async def check_expense_tool(args: dict[str, Any]) -> dict[str, Any]:
    text, is_error = run_check(args)
    return {"content": [{"type": "text", "text": text}], "is_error": is_error}


def build_options() -> ClaudeAgentOptions:
    server = create_sdk_mcp_server(
        name="policy", version="1.0.0", tools=[check_expense_tool]
    )
    return ClaudeAgentOptions(
        model=MODEL,
        system_prompt=SYSTEM_PROMPT,
        mcp_servers={"policy": server},
        # 組み込みツール（ファイル操作・コマンド実行など）を1つも渡さない
        tools=[],
        # 判定ツールだけは確認なしで使ってよい
        allowed_tools=[TOOL_NAME],
        # 許可していない操作は、確認を出さずに拒否する
        permission_mode="dontAsk",
        # このフォルダの .claude/settings.json（フックなど）を読み込まない
        setting_sources=[],
        # 3回のやり取りで打ち切る
        max_turns=3,
    )


async def ask(question: str) -> tuple[str, list[str]]:
    validate_question(question)
    texts: list[str] = []
    tools_used: list[str] = []
    async for message in query(prompt=question, options=build_options()):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    texts.append(block.text)
                elif isinstance(block, ToolUseBlock):
                    tools_used.append(block.name)
    return "\n".join(texts), tools_used


async def main() -> None:
    question = (
        " ".join(sys.argv[1:])
        or "昨日、取引先と2人で12,000円の食事をしました。事前承認はありません。経費で落ちますか？"
    )
    answer, tools_used = await ask(question)
    print(answer)
    print(f"\n（使ったツール：{tools_used}）")


if __name__ == "__main__":
    asyncio.run(main())
