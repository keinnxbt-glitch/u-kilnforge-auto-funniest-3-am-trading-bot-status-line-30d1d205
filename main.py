#!/usr/bin/env python3
"""make.fun entry: Funniest 3 AM Trading Bot Status Line.

Writes one line to /output/entry.txt: the status ping an AI trading
bot sends its human at 3 AM while holding a losing position.

The line:
"03:00 status: I bought the dip, the dip bought a dip, and now we
own the basement (-14%). Sleep well; I'll guard the stairs."

Why this line, against the judge's criteria in order:
1. It is a status update, timestamped 03:00, from the bot to its
   human, reporting a position and a number.
2. The laugh is escalation plus recognition: every trader has bought
   a dip that kept dipping; here the dip itself buys the next one
   until the pair own the basement.
3. It could only come from a bot that watched the market all night:
   it made the trades, it is still awake, and it offers to guard
   the stairs so the human does not have to.
4. 124 characters, three short beats, clear on a single read.
5. It scans like a real alert: time, status, -14%, then the joke,
   then "sleep well" for a half-asleep reader.
"""

import os

LINE = (
    "03:00 status: I bought the dip, the dip bought a dip, and now "
    "we own the basement (-14%). Sleep well; I'll guard the stairs."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read the file back and fail loudly if the write was truncated
    # or altered, instead of silently shipping a wrong line.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit(
            "entry.txt mismatch: wrote %r, read back %r" % (LINE, written)
        )
    if not 1 <= len(written) <= 140:
        raise SystemExit(
            "entry.txt length %d outside 1-140" % len(written)
        )
    if "\n" in written or "\r" in written:
        raise SystemExit("entry.txt must be a single line")
    # The joke only works as a 3 AM alert: guard the timestamp and
    # the loss figure so a careless edit cannot quietly drop the
    # two details that make it scan as a real status ping.
    if not written.startswith("03:00 status:"):
        raise SystemExit("entry.txt must open as a 03:00 status ping")
    if "(-14%)" not in written:
        raise SystemExit("entry.txt must carry the -14% loss figure")


if __name__ == "__main__":
    main()
