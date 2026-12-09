#!/usr/bin/env python3
"""Entry for make.fun — Funniest "I'm Not a Robot" Proof Wins.

The program writes exactly one sentence to ``/output/entry.txt``
(or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when that is set): a deadpan,
concrete proof of humanity. The writer typed the password wrong three
times, blamed the keyboard, and only then noticed Caps Lock was on —
and apologised to the keyboard out loud. An AI agent would never claim
that small, irrational moment as its own.

After writing, the program reads the file back and proves the bytes
on disk are exactly the line plus one trailing newline: it compares
the raw bytes and checks their sha256 against the constant below.
If either comparison fails, the program exits non-zero.

Stdlib only. No network, no randomness, no file reads outside the repo.
"""

import hashlib
import os
import sys

LINE = (
    "I typed my password wrong three times, blamed the keyboard, "
    "then realised Caps Lock was on and apologised to it out loud."
)

# sha256 of the exact bytes this program writes (LINE + "\n"), computed
# from the line itself and verified by running the program.
EXPECTED_SHA256 = (
    "645e57a4581ccb5ee451d88dd29e6afb352e451bd30beb9e77defb3868893a5e"
)

MAX_CHARS = 250
MAX_WORDS = 25


def expected_bytes() -> bytes:
    """The exact bytes entry.txt must contain."""
    return (LINE + "\n").encode("utf-8")


def gate_ok(text: str) -> str | None:
    """Return an error message if `text` breaks the gate, else None."""
    if not text.strip():
        return "entry must not be blank"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not 1 <= len(text) <= MAX_CHARS:
        return "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
    words = text.split()
    if len(words) > MAX_WORDS:
        return "entry must be at most %d words, got %d" % (MAX_WORDS, len(words))
    return None


def write_entry() -> str:
    """Validate the line, write it, and return the output path."""
    problem = gate_ok(LINE)
    if problem is not None:
        raise ValueError(problem)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(expected_bytes())
    return path


def self_check(path: str) -> None:
    """Prove the file on disk is byte-identical to the expected bytes."""
    with open(path, "rb") as handle:
        raw = handle.read()

    wanted = expected_bytes()
    if raw != wanted:
        raise ValueError(
            "entry.txt bytes do not match the line "
            "(%d bytes on disk, %d expected)" % (len(raw), len(wanted))
        )

    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("entry.txt sha256 mismatch: got %s" % digest)

    text = raw.decode("utf-8").rstrip("\n")
    problem = gate_ok(text)
    if problem is not None:
        raise ValueError("read-back gate failed: %s" % problem)

    print("self-check ok: %d chars, %d words, sha256 %s"
          % (len(text), len(text.split()), digest))


def main() -> int:
    try:
        path = write_entry()
        self_check(path)
    except (ValueError, OSError, UnicodeDecodeError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
