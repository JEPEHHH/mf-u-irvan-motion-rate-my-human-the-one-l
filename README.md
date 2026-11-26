# Rate My Human — One-Line Review

A tiny deterministic writer for the make.fun "Rate My Human: The One-Line Review" contest.

Running `python3 main.py` writes one review line to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else. No dependencies, no network, no
API keys — standard library only. The line is validated against the contest
gate (UTF-8, 1 to 200 characters, single non-blank line) before it is written.
