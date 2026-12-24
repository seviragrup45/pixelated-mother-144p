"""Generate the competition entry for 'One Word for Your Wi-Fi Speed Right Now'.

Entry economy: one Wi-Fi word ("Pixelated.") sets the mosaic-blur visual, then
four jargon-free words deliver an instant wholesome-to-illicit contrast landing
on the final-word twist ("censored.").
"""

from __future__ import annotations

import os
from pathlib import Path

SUBMISSION_TEXT = "Pixelated. Even Grandma looks censored."
MAX_ENTRY_CHARS = 180


def resolve_output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def write_entry(text: str, output_dir: Path) -> Path:
    stripped = text.strip()
    if not (1 <= len(stripped) <= MAX_ENTRY_CHARS):
        raise ValueError(f"Entry must be 1-{MAX_ENTRY_CHARS} non-whitespace characters.")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(stripped + "\n", encoding="utf-8")
    return target


def main() -> None:
    write_entry(SUBMISSION_TEXT, resolve_output_directory())


if __name__ == "__main__":
    main()
