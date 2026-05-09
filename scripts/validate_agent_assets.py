from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    tools_path = root / "config" / "agent_tools.json"
    prompt_path = root / "config" / "agent_prompt.md"

    tools = json.loads(tools_path.read_text(encoding="utf-8"))
    prompt = prompt_path.read_text(encoding="utf-8")

    required_tool_names = {
        "find_emergency_vets",
        "search_adoptable_pets",
        "find_rescuers",
    }
    existing_names = {tool.get("name") for tool in tools}
    missing = sorted(required_tool_names - existing_names)
    if missing:
        raise RuntimeError(f"Missing required tools: {missing}")

    if "Bengaluru" not in prompt and "Bangalore" not in prompt:
        raise RuntimeError("Prompt does not contain Bengaluru/Bangalore context.")

    print("agent-assets-ok")
    print(f"tools={len(tools)}")
    print(f"names={sorted(existing_names)}")


if __name__ == "__main__":
    main()
