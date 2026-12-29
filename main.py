#!/usr/bin/env python3
"""Entry program for the make.fun bounty
'Your Alarm Clock Went on Strike - One-Sentence Excuse'
(u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263).

Standard library only: writes the fixed entry line to entry.txt in
the output directory. Every run produces byte-identical output.
"""
import os

LINE = (
    "I quit: you snoozed me nine times, so today I keep every minute "
    "you stole and let the train, the meeting, and your excuse all "
    "leave without you."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUT_NAME = "entry.txt"


def main():
    # Gate accepts 1..280 characters of UTF-8, one line, no trailing
    # newline. Verify the exact text before writing it out.
    assert 1 <= len(LINE) <= 280, "entry line out of range"
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.encode("utf-8").decode("utf-8") == LINE
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, OUT_NAME), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
