"""Write the alarm clock strike sentence, nine snoozes deep."""

import os
from pathlib import Path

LINE = (
    "I quit: you snoozed me nine times, so today I keep every minute "
    "you stole and let the train, the meeting, and your excuse all "
    "leave without you."
)


def run() -> None:
    assert 1 <= len(LINE) <= 280
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    run()
