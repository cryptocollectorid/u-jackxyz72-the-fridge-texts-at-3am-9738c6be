#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one short line a fridge sends its owner."""

import os
import sys
from pathlib import Path

TEXT = (
    "u up? that leftover fried rice you swore you'd eat 'tomorrow' "
    "— it's been tomorrow for six days. it needs closure."
)


def main() -> int:
    if not 1 <= len(TEXT) <= 160:
        print(f"gate failed: {len(TEXT)} chars (must be 1-160)", file=sys.stderr)
        return 1
    if "\n" in TEXT or "\r" in TEXT:
        print("gate failed: text must be a single line", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "entry.txt"
    out_path.write_text(TEXT, encoding="utf-8")
    print(f"wrote {out_path} ({len(TEXT)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
