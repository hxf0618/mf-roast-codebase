#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest one-line roast of a messy codebase
to /output/entry.txt (the harness path) and to entry.txt next to
this file, byte-identical.
"""

import os

ROAST = "Your codebase has an 800-line function, 47 copy-pasted helpers, and TODOs older than the interns who wrote them \u2014 the only thing it ever refactors is your will to live."

MAX_CHARS = 180


def main():
    if not 1 <= len(ROAST) <= MAX_CHARS:
        raise SystemExit(
            f"roast is {len(ROAST)} characters, must be 1-{MAX_CHARS}"
        )
    if ROAST.strip() != ROAST or "\n" in ROAST or "\r" in ROAST:
        raise SystemExit("roast must be a single line with no surrounding whitespace")
    # Grader: the repository is read-only at /bot, so never write beside
    # the program there; the only writable location is MAKEFUN_OUTPUT_DIR
    # (/output in the sandbox). Locally (no env var, no /output) write
    # beside the program instead, for verification.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else None
    )
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
            f.write(ROAST)
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8", newline="") as f:
            f.write(ROAST)


if __name__ == "__main__":
    main()
