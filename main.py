"""Your Houseplant's One-Line Review of You.

A tiny program for the make.fun bounty of the same name. It writes exactly
one line -- the review a houseplant would give its caretaker -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Standard library only, fully deterministic: no network, no clock, no
randomness. The line is written verbatim, with no trailing newline, so the
file holds exactly the review and nothing else.

Why a fixed string instead of generating the line at run time: the bounty
judges one finished line, and a program that composes its text on the fly
could drift between runs. Pinning the reviewed line in the source keeps the
two grader runs byte-identical by construction.
"""

import os

ENTRY = "Performance review: he waters me like a deadline \u2014 late, all at once, then silence for weeks. Two stars; the windowsill saves him."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
