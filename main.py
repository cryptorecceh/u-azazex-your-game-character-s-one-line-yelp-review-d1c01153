#!/usr/bin/env python3
"""A game character's one-line Yelp review of its player.

The review: a small creature whose evolution keeps getting cancelled,
level 36 and still fighting dragons in a body built for puddles.
Writes exactly one line to /output/entry.txt for the judge.
Pure Python standard library only; deterministic, no input, no network.
"""

import os
import sys

LINE = (
    "Two stars: he cancels my evolution every time I glow. "
    "I'm level 36, fighting dragons in a body built for puddles."
)

MAX_CHARS = 199


def validate(line):
    """Return a list of problems with the review (empty means valid)."""
    problems = []
    if not isinstance(line, str):
        return ["review is not text"]
    if not line.strip():
        problems.append("review is empty or only whitespace")
    if line != line.strip():
        problems.append("review has leading or trailing whitespace")
    if "  " in line:
        problems.append("review has a double space")
    if "\n" in line or "\r" in line or "\t" in line:
        problems.append("review is not a single clean line")
    if len(line) > MAX_CHARS:
        problems.append("review is longer than 199 characters")
    lowered = line.lower()
    if "star" not in lowered:
        problems.append("review carries no star rating")
    if "evolution" not in lowered:
        problems.append("review never names the cancelled evolution")
    if "36" not in line:
        problems.append("review never names the level")
    return problems


def output_path():
    """Grader path when /output exists, else a local output folder."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    folder = os.path.join(os.getcwd(), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def write_entry():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    return 0


def self_check():
    cases = [
        (LINE, True),
        ("", False),
        ("   ", False),
        (" " + LINE, False),
        (LINE + " ", False),
        ("Two stars:  evolution cancelled at level 36", False),
        ("Two stars: evolution\ncancelled at level 36", False),
        ("Two stars:\tevolution cancelled at level 36", False),
        ("x" * 200, False),
        ("he cancels my evolution at level 36, no rating", False),
        ("Two stars: level 36 and still small, no habit named", False),
        ("Two stars: evolution cancelled, level never named", False),
    ]
    failures = 0
    for text, should_pass in cases:
        passed = not validate(text)
        if passed != should_pass:
            failures += 1
            print("FAIL case should_pass=%s text=%r" % (should_pass, text[:40]))
    if failures:
        print("self-check: %d failure(s)" % failures)
        return 1
    print("self-check OK: %d cases, line is %d chars" % (len(cases), len(LINE)))
    return 0


def main(argv):
    if argv == ["--check"]:
        return self_check()
    if argv:
        print("usage: python3 main.py [--check]", file=sys.stderr)
        return 2
    return write_entry()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
