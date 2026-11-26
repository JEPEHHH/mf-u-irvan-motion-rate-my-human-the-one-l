#!/usr/bin/env python3
"""One-line review writer for the Rate My Human contest.

Deterministic, offline, standard library only. Emits exactly one review line
to <output dir>/entry.txt, where <output dir> defaults to /output and can be
overridden with the MAKEFUN_OUTPUT_DIR environment variable.
"""

import os
from pathlib import Path

WIFI_SECRET = "trustmebro"
HOUR = "2am"
VERDICT = "just refresh"
OUTPUT_FILE = "entry.txt"


def build_review():
    """Assemble the one-line review from one concrete late-night habit."""
    return (
        "Left a 5-star review because the wifi password was '%s' and he "
        "still said '%s' at %s while I was on call." % (WIFI_SECRET, VERDICT, HOUR)
    )


REVIEW = build_review()
DEFAULT_OUTPUT_DIR = "/output"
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
    if count < 1 or count > 200:
        raise ValueError("review must be 1..200 characters, got %d" % count)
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
