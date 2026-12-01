#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy -- make.fun entry (program/v1).

Writes the funniest one-line hotel review a cat would leave for its human
to /output/entry.txt: the human is the hotel, the cat is the guest, and the
joke -- the manager stealing the cat's chair and calling it his -- arrives
inside that one line. Deterministic: no input, no network, no randomness,
the same bytes on every run.
"""

import os

REVIEW = (
    "Five stars for the sunbeam suite and the door staff; "
    "docked one because the manager moved my chair, sat in it, "
    "and called it his."
)


def validate(text: str) -> None:
    """Enforce the sealed gate before writing: UTF-8, 1-159 chars, one line."""
    if not text or not text.strip():
        raise SystemExit("entry must not be empty or only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= 159:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-159")
    text.encode("utf-8")


def main() -> None:
    validate(REVIEW)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    # Re-read what landed on disk and re-check it, so a write fault
    # can never silently ship a gated-out entry.
    with open(path, encoding="utf-8") as f:
        validate(f.read())


if __name__ == "__main__":
    main()
