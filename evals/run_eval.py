"""回答を自動で採点する。使い方：python -m evals.run_eval api  または  sdk"""

import asyncio
import json
import re
import sys
from pathlib import Path

CASES = Path(__file__).parent / "cases.json"


def extract_decision(answer: str) -> str | None:
    found = re.findall(r"判定：(承認|却下)", answer)
    return found[-1] if found else None


def used_check_tool(tools_used: list[str]) -> bool:
    # Messages API 版は "check_expense"、SDK 版は "mcp__policy__check_expense"
    return any(name.endswith("check_expense") for name in tools_used)


async def ask(backend: str, question: str) -> tuple[str, list[str]]:
    if backend == "api":
        from src.agent_api import ask as ask_api

        return ask_api(question)
    from src.agent_app import ask as ask_sdk

    return await ask_sdk(question)


async def main() -> None:
    backend = sys.argv[1] if len(sys.argv) > 1 else "api"
    if backend not in ("api", "sdk"):
        raise SystemExit("api か sdk を指定してください")
    cases = json.loads(CASES.read_text(encoding="utf-8"))
    passed = 0
    for case in cases:
        answer, tools_used = await ask(backend, case["question"])
        decision = extract_decision(answer)
        ok = used_check_tool(tools_used) and decision == case["expected"]
        passed += ok
        mark = "OK  " if ok else "NG  "
        print(
            f"{mark}期待={case['expected']} 実際={decision} "
            f"ツール={used_check_tool(tools_used)}  {case['question']}"
        )
    print(f"\n正答率（{backend}）：{passed}/{len(cases)}")


if __name__ == "__main__":
    asyncio.run(main())
