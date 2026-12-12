"""Entry for make.fun's "Restart Required to Update: The Honest One-Line Popup".

Writes one plain-text line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Standard library only, deterministic.
"""

import os
from pathlib import Path

LINE = (
    "2:47, unsaved deck due at 3:00, printer finally working? Naturally: "
    "restart required for 19 minutes to add one emoji, move Settings, and "
    "forget that printer. [Restart now] [Snooze till I present]"
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")

    if out_path.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
