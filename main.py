"""Emit the bathroom-mirror note entry for the make.fun bounty.

Reads ``entry.txt`` next to this file, checks it is a single line of
at most 140 characters, copies it to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output/entry.txt``, mode 0644) and echoes it to stdout.
No network access and no randomness: every run emits identical bytes.
"""

import os
from pathlib import Path

MAX_CHARS = 140


def main():
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8")
    line = text.rstrip("\n")
    if not line or "\n" in line or "\r" in line or len(line) > MAX_CHARS:
        raise SystemExit("entry must be one line of at most 140 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")
    os.chmod(out_path, 0o644)
    print(line)


if __name__ == "__main__":
    main()
