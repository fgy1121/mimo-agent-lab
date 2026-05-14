from __future__ import annotations

import argparse
from pathlib import Path


def estimate_tokens(text: str) -> int:
    """Rough token estimate.

    This is intentionally dependency-free. For mixed Chinese/English text, a
    practical rough estimate is max(len(text) / 2, word_count * 1.3).
    Replace this with the official tokenizer when MiMo provides one.
    """
    stripped = text.strip()
    if not stripped:
        return 0

    char_based = len(stripped) / 2
    word_based = len(stripped.split()) * 1.3
    return int(max(char_based, word_based))


def estimate_file(path: Path) -> int:
    return estimate_tokens(path.read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Estimate token usage for text files.")
    parser.add_argument("paths", nargs="+", help="Files or directories to estimate.")
    args = parser.parse_args()

    total = 0
    for raw_path in args.paths:
        path = Path(raw_path)
        if path.is_dir():
            files = sorted(p for p in path.rglob("*") if p.suffix.lower() in {".md", ".txt", ".py", ".jsonl"})
        else:
            files = [path]

        for file_path in files:
            tokens = estimate_file(file_path)
            total += tokens
            print(f"{file_path}: ~{tokens:,} tokens")

    print(f"\nTotal: ~{total:,} tokens")


if __name__ == "__main__":
    main()
