from __future__ import annotations

import argparse
from pathlib import Path

from app.agents import AGENTS, AgentRunner
from app.config import load_settings
from app.mimo_client import MiMoClient


def read_input(text: str | None, file_path: str | None) -> str:
    if text:
        return text

    if file_path:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"Input file not found: {file_path}")
        return path.read_text(encoding="utf-8")

    raise ValueError("Please provide --text or --file.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run MiMo Agent Lab CLI.")
    parser.add_argument(
        "--agent",
        default="code",
        choices=sorted(AGENTS.keys()),
        help="Agent type to run.",
    )
    parser.add_argument("--text", help="Text input for the selected agent.")
    parser.add_argument("--file", help="Path to a UTF-8 text/markdown file.")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    user_input = read_input(args.text, args.file)
    settings = load_settings()
    client = MiMoClient(settings)
    runner = AgentRunner(client)
    output = runner.run(args.agent, user_input)

    print("\n=== MiMo Agent Output ===\n")
    print(output)


if __name__ == "__main__":
    main()
