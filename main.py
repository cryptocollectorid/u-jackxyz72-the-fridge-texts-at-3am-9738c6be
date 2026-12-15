#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one short line a fridge sends its owner."""

import os
import sys
from pathlib import Path

TEXT = (
    "u up? that leftover fried rice you swore you'd eat 'tomorrow' "
    "— it's been tomorrow for six days. it needs closure."
)


def validate_text(text: str) -> str | None:
    """Return a gate-failure message, or None when the line is valid."""
    if not 1 <= len(text) <= 160:
        return f"gate failed: {len(text)} chars (must be 1-160)"
    if "\n" in text or "\r" in text:
        return "gate failed: text must be a single line"
    if text != text.strip():
        return "gate failed: text must not have leading/trailing whitespace"
    return None


def main() -> int:
    if error := validate_text(TEXT):
        print(error, file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "entry.txt"
    # Write via a sibling temp file and rename, so a crash mid-write can
    # never leave a truncated entry.txt behind for the judge to read.
    tmp_path = output_dir / ".entry.txt.tmp"
    tmp_path.write_text(TEXT, encoding="utf-8")
    tmp_path.replace(out_path)
    print(f"wrote {out_path} ({len(TEXT)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
