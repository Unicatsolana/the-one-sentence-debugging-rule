"""The One-Sentence Debugging Rule entry: writes one rule to entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "When a check turns green after a silent failure, force it red once "
    "— break the input, quote the failure it prints, restore it "
    "— or a mock or cache may still be lying to you."
)


def check_gate(text: str) -> None:
    """Fail loudly rather than ship a line the gate would reject."""
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.endswith("."), "entry must be a single finished sentence"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert "!" not in text and "?" not in text, "entry must be a single sentence"


def main() -> None:
    check_gate(ENTRY_TEXT)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
