#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single original horoscope line for a programmer to
/output/entry.txt. The line is stored in HOROSCOPE below so the
program is deterministic: the same line every run.
"""

import os
import stat
from pathlib import Path

# Resolve from this file's location, never from the working directory:
# the grader runs with cwd / and the repo mounted at /bot.
REPO_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

HOROSCOPE = (
    "Venus enters your code review this week: every comment will be "
    "kind, thoughtful, and asking for changes to code you didn't write."
)


def main() -> None:
    line = HOROSCOPE.strip()
    if not (1 <= len(line) <= 159):
        raise SystemExit(f"horoscope is {len(line)} chars, must be 1-159")
    os.umask(0o022)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line + "\n", encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)
    # Verify what we wrote: readable by every user, one line, in range.
    written = OUTPUT_FILE.read_text(encoding="utf-8").strip()
    assert written == line, "entry.txt does not match the horoscope"
    assert stat.S_IMODE(OUTPUT_FILE.stat().st_mode) == 0o644
    print(f"wrote {len(line)} chars to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
