#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny excuse line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when run outside the grader sandbox).

The line: someone poured their heart into three paragraphs, and the
reply was a single letter. The excuse escalates absurdly -- the
paragraphs were read twice, forwarded to a lawyer, and the lawyer's
professional advice was to reply "k". The "k" itself is the punchline.
"""

import os
import sys
from pathlib import Path

# Output gate: the entry is one line of 1-280 characters, non-blank.
# The file gets the line plus a single trailing newline; stdout prints
# the bare line. The sentence itself must stay byte-for-byte identical.
LINE = "I read all three paragraphs twice, forwarded them to my lawyer, and he advised me to reply: k."


def main() -> None:
    chars = len(LINE)
    if not 1 <= chars <= 280 or not LINE.strip():
        raise SystemExit(f"entry line is {chars} characters; gate needs 1-280")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(LINE)
    print(f"entry: {chars} characters -> {target}", file=sys.stderr)


if __name__ == "__main__":
    main()
