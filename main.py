#!/usr/bin/env python3
"""The One Percent Excuse — the excuse a laptop gives for dying at 1%.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only, deterministic, no network.

The gate: the file must be UTF-8 text of 1 to 200 characters, not only
whitespace. The line below is 103 characters, one sentence, spoken by the
laptop itself in its last moment.
"""

import os
import sys

LINE = "I'm at one percent, and I'm spending my last bit of power on this sentence instead of your spreadsheet."


def main() -> int:
    if not (1 <= len(LINE) <= 200):
        print(f"gate failed: line is {len(LINE)} characters, need 1-200", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("gate failed: line is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != LINE:
        print("verification failed: output does not match the line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
