#!/usr/bin/env python3
"""Write the one-line excuse for missing the 9 AM call to entry.txt."""

import os
import re
import sys

ENTRY = (
    "Sorry I missed the 9 AM call: locked out in pajamas with the trash, "
    "negotiating re-entry with a neighbor I'd never met."
)


def check(text: str) -> None:
    """Enforce the real gate: UTF-8 text, 1-120 chars, not only whitespace.

    The brief also asks for a single line / single sentence, so reject
    embedded newlines and more than one sentence-ending mark. Sentence
    ends are counted with [.!?](?:\\s|$) so punctuation inside a token
    (e.g. a domain) is never mistaken for a sentence break.
    """
    if not (1 <= len(text) <= 120):
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    sentences = len(re.findall(r"[.!?](?:\s|$)", text))
    if sentences > 1:
        raise ValueError(f"entry must be one sentence, counted {sentences}")
    # The brief's first criterion: it must read as an excuse for this
    # specific missed call, not a generic apology, so name the call.
    if "9 AM call" not in text:
        raise ValueError("entry must name the missed 9 AM call")
    text.encode("utf-8")  # raises if not encodable


def main() -> int:
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    # Read back and re-validate exactly what landed on disk.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        raise ValueError("read-back does not match the entry text")
    check(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
