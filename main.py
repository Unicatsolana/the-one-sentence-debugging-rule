"""Entry for The One-Sentence Debugging Rule.

The whole deliverable is a single sentence written to ``entry.txt``
inside the output directory (``$OUTPUT_DIR``, defaulting to
``/output``). The sentence is about the nastiest debugging trap:
a check that silently failed and then reports success. A green
result you never saw go red proves nothing, because a mock, a
cache, or a swallowed error can fake the pass. So the rule tells
you to break the input on purpose, read the failure out loud,
then put things back.

This module guards the gate itself before writing anything: if
the sentence ever drifts outside the rules (length, one line,
one sentence), it raises instead of shipping a bad entry.
"""

import os
from pathlib import Path

# The entry sentence. Keep it exactly as judged: one sentence,
# no abbreviations (a stray period would read as a second
# sentence), and short enough to quote mid-debug.
ENTRY_TEXT = (
    "When a check turns green after a silent failure, force it red once "
    "— break the input, quote the failure it prints, restore it "
    "— or a mock or cache may still be lying to you."
)

MIN_CHARS = 1
MAX_CHARS = 200


def check_gate(text: str) -> None:
    """Raise AssertionError if ``text`` would fail the entry gate.

    The gate wants UTF-8 text of 1-200 characters that is not
    only white space; the brief adds that it must be exactly
    one sentence on one line. Each rule gets its own message so
    a failure says precisely which rule broke.
    """
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, gate allows {MIN_CHARS}-{MAX_CHARS}"
    )
    assert text.strip(), "entry is only white space"
    assert text == text.strip(), "entry must not have padding spaces"
    assert "\t" not in text and "  " not in text, (
        "entry must use single spaces between words"
    )
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.endswith("."), "entry must end with a full stop"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert "!" not in text and "?" not in text, (
        "entry must be a single declarative sentence"
    )


def output_path() -> Path:
    """Where entry.txt goes: $OUTPUT_DIR if set, else /output."""
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    check_gate(ENTRY_TEXT)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write raw UTF-8 bytes with no trailing newline, so the
    # file holds exactly the sentence and nothing else. That
    # keeps repeat runs byte-identical.
    path.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
