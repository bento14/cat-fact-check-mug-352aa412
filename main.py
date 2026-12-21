#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Writes exactly one line to entry.txt: no trailing newline, no second
line, no explainer. Before writing, the program proves the line would
pass the competition gate (UTF-8, 1 to 280 characters, not only
whitespace, one line, no link) and fails loudly instead of shipping a
line that would be refused.

The joke in three beats: the confession, the mug's claim, the verdict.
The cat is not sorry and not even defensive -- it treats knocking the
mug off the table as editorial duty. The slogan is the concrete
detail; "fact-check" is the twist that reframes vandalism as rigour,
and the cat's ego does the rest: of course the claim needed checking,
in front of the actual best creature in the house.
"""

import os
import sys

MAX_CHARS = 280

# Beats, revised on read-aloud (second pass): an em dash draft read
# literary and slow; the semicolon keeps the confession flat and lets
# "fact-check it" land as the last, shortest beat. "Someone had to"
# beat "I had to" -- the shrug of a cat who would do it again.
CONFESSION = "I knocked over the mug"
CLAIM = "that said 'World's Best Human'"
VERDICT = "someone had to fact-check it."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s %s; %s" % (CONFESSION, CLAIM, VERDICT)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the gate or the brief, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    if "http://" in text or "https://" in text or "www." in text:
        failures.append("entry must contain no link")
    # The brief, checked mechanically where it can be: first-person cat
    # voice confessing the knock, and no apology anywhere in it.
    if not text.startswith("I knocked over"):
        failures.append("entry must open in the cat's own voice")
    if "sorry" in text.lower():
        failures.append("the cat is not sorry")
    # One clean sweep: a single sentence, ending on the verdict's full
    # stop, with the mug's slogan quoted exactly once.
    if not text.endswith("."):
        failures.append("entry must land on a full stop")
    if text.count("'World's Best Human'") != 1:
        failures.append("the mug's slogan must appear once, quoted")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
