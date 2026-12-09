"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one line: a single-sentence proof of humanity, to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when set).

The line is one concrete, specific detail delivered deadpan: a password
typed wrong three times, a keyboard blamed for it, and then the
realisation that Caps Lock was on — followed by an apology to the
keyboard, out loud. No stock CAPTCHA joke, no confession-plus-punchline
pile-up — just a small, irrational, unmistakably human moment.

Python standard library only, deterministic, no network access.
"""

import os
import sys

LINE = (
    "I typed my password wrong three times, blamed the keyboard, "
    "then realised Caps Lock was on and apologised to it out loud."
)


def main() -> int:
    # Validate the line before writing anything.
    if not LINE:
        print("error: line is empty", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 250:
        print(
            "error: line must be 1-250 characters, got %d" % len(LINE),
            file=sys.stderr,
        )
        return 1
    if len(LINE.split()) > 25:
        print(
            "error: line must be at most 25 words, got %d" % len(LINE.split()),
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    # Verify what was written: read it back and confirm it is byte-identical
    # to the line (plus the single trailing newline), so a silent
    # write failure or encoding surprise can never ship a wrong entry.
    with open(output_path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != LINE + "\n":
        print("error: entry.txt does not match the line", file=sys.stderr)
        return 1
    if not 1 <= len(written.rstrip("\n")) <= 250:
        print("error: verified entry length out of range", file=sys.stderr)
        return 1
    if len(written.rstrip("\n").split()) > 25:
        print("error: verified entry word count out of range", file=sys.stderr)
        return 1

    print("Wrote %d characters to %s" % (len(LINE), output_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
