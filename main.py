"""Mom Just Learned to Text: The One-Liner — make.fun entry.

Writes one line of at most 120 characters, the funniest text a mom sends
right after learning to text, to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt).
"""

import os
from pathlib import Path

ENTRY = (
    "Your brother taught me screenshots. I have the one where you called "
    "my meatloaf 'fine.' Sunday 6. Bring dessert. Mom"
)


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry contains control characters")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters")
    if "  " in text or text != text.strip():
        raise ValueError("entry must have clean single spacing")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
