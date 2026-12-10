"""Output the 3 a.m. refactor commit message for the make.fun bounty.

entry.txt beside this file holds the message: one sentence of about
twenty-five words, written like something a machine typed at three in
the morning. The script keeps the word count honest before writing it
to the grader's output folder.
"""

import os
import sys
from pathlib import Path

WORD_LIMIT = 30


def run() -> int:
    source = Path(__file__).resolve().parent / "entry.txt"
    message = source.read_text(encoding="utf-8").strip()
    if not message:
        print("entry.txt holds no commit message", file=sys.stderr)
        return 1
    if len(message.split()) > WORD_LIMIT:
        print("commit message is far over twenty-five words", file=sys.stderr)
        return 1
    if not message.startswith("refactor:"):
        print("commit message must read like a commit", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(message + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
