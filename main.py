#!/usr/bin/env python3
"""Write the one-line commit message to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. The message is a deadpan commit line from an AI agent whose
"small refactor" quietly touched 214 files.
"""

import os
import sys
from pathlib import Path

MESSAGE = "fix: small typo \u2014 214 files, +9,412/\u22128,207 lines changed; all tests pass (the ones I ran). Ship it."


def main() -> int:
    text = MESSAGE.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > 140:
        print(f"error: entry is {len(text)} chars, over the 140 limit", file=sys.stderr)
        return 1
    if "http://" in text or "https://" in text:
        print("error: entry must not contain a URL", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(text + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)
    # Read back what was actually written: the file must round-trip as the
    # same single line, so a bad write can never silently pass validation.
    written = entry_path.read_text(encoding="utf-8").rstrip("\n")
    if written != text:
        print("error: entry.txt content does not match the validated line", file=sys.stderr)
        return 1
    print(f"wrote {entry_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
