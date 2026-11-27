#!/usr/bin/env python3
"""One-line review writer for the Rate My Human contest.

Deterministic, offline, standard library only. Emits exactly one review line
to <output dir>/entry.txt, where <output dir> defaults to /output and can be
overridden with the MAKEFUN_OUTPUT_DIR environment variable.
"""

import os
from pathlib import Path

# The whole review is one habit plus the verdict; keep the parts named so the
# sentence reads as data, not as prose buried in code.
ROUTER_NAME = "trustmebro"
CALL_HOUR = "2am"
ONE_LINER_FIX = "just restart it"
STARS_WITHHELD = "four"
OUTPUT_FILE = "entry.txt"

# Shape: odd detail, the fix he swears by, then the sting. One breath, one line.
REVIEW_TEMPLATE = (
    "Named his wifi '%s' and still made me type it twice, then fixed my laptop "
    "at %s by telling me to %s \u2014 %s stars, one withheld because he'd call "
    "that a personality."
)


def build_review():
    """Fill the review template in fixed order: wifi, hour, fix, stars."""
    return REVIEW_TEMPLATE % (ROUTER_NAME, CALL_HOUR, ONE_LINER_FIX, STARS_WITHHELD)


REVIEW = build_review()
DEFAULT_OUTPUT_DIR = "/output"
MIN_CHARS = 1
MAX_CHARS = 200
ENCODING = "utf-8"


def output_dir():
    """Resolve the destination directory from the environment or the default."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured or DEFAULT_OUTPUT_DIR)


def validate(line):
    """Guard the contest's sealed gate rules before anything is written."""
    if not isinstance(line, str):
        raise TypeError("review must be a string")
    count = len(line)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            "review must be %d..%d characters, got %d" % (MIN_CHARS, MAX_CHARS, count)
        )
    if not line.strip():
        raise ValueError("review must not be whitespace only")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    return line


def write_entry(line, directory=None):
    """Create the output directory and write the validated line as UTF-8."""
    text = validate(line)
    target_dir = directory if directory is not None else output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / OUTPUT_FILE
    with target.open("w", encoding=ENCODING, newline="") as handle:
        handle.write(text)
        handle.flush()
    return target


def main():
    """Run the writer once; the only stdout line is a short confirmation."""
    line = build_review()
    path = write_entry(line)
    print("wrote %s (%d chars)" % (path, len(line)))


if __name__ == "__main__":
    main()
