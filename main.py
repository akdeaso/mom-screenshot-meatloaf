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


MAX_CHARS = 120


def validate(text: str) -> None:
    """Enforce the competition contract: one printable-ASCII line,
    clean spacing, at most MAX_CHARS characters."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if not text.isascii() or not text.isprintable():
        raise ValueError("entry must be printable ASCII")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry contains control characters")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if "  " in text or text != text.strip():
        raise ValueError("entry must have clean single spacing")


def write_atomically(path: Path, content: str) -> None:
    """Write via a sibling temp file then rename, so a reader never
    observes a partially written entry."""
    tmp_path = path.with_name(path.name + ".tmp")
    tmp_path.write_text(content, encoding="utf-8", newline="\n")
    tmp_path.replace(path)


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    write_atomically(out_dir / "entry.txt", ENTRY + "\n")


if __name__ == "__main__":
    main()
