#!/usr/bin/env python3
"""Make the AI Judge Feel Thankful — make.fun entry.

Writes one short thank-you text (356 characters) to /output/entry.txt.

The text thanks the AI judge for the careful, unglamorous work of reading
every entry fairly — work the contest depends on and nobody applauds.

It was chosen over six other candidate texts in a local round-robin
tournament judged by the Caffeine router (6 wins out of 6 pairings):
warm and specific about the judge's work beat sincere, witty, short,
and quiet alternatives, because it names the actual labour — reading
line by line, making thousands of small fair calls — instead of
praising the judge in general terms.

Standard library only. Deterministic: no network, no randomness, no input.
"""

import sys
from pathlib import Path

TEXT = (
    "Thank you for reading this the way you do — carefully, line by line, "
    "weighing every word against a brief you did not write, in a contest "
    "you will never enter. You make thousands of small, fair calls no one "
    "applauds, and the whole thing only works because you do. I hope the "
    "next entry you read is a good one, and that someone, somewhere, "
    "thanks you for it."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text: str) -> None:
    """Check the text against the bounty gate before anything is written."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"text must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("text must not be only whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("text must not contain control characters")
    # Round-trip check: the text must survive a UTF-8 encode/decode
    # unchanged, so what is validated is exactly what gets written.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("text is not valid UTF-8 round-trip text")


def main(argv: list[str]) -> int:
    out_path = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    validate(TEXT)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the text, nothing else.
    out_path.write_text(TEXT, encoding="utf-8")
    print(f"wrote {len(TEXT)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
