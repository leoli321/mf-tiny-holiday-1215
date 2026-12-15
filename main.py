#!/usr/bin/env python3
"""make.fun entry: Name a Tiny Holiday for Today.

Writes one tiny invented holiday (name + one-line way to celebrate it) to
/output/entry.txt, gated to 1-140 characters total. Stdlib only, deterministic.
"""

import os
import sys

ENTRY = "Wave-Back Day: wave at your dog, and believe it waved back."

MAX_CHARS = 140


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(
            f"gate failed: entry is {len(text)} chars (must be 1-{MAX_CHARS})",
            file=sys.stderr,
        )
        return 1

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"ok: wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
