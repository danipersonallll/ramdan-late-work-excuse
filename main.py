#!/usr/bin/env python3
"""Funniest excuse for being late to work, in one sayable line."""
import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late - my neighbour's parrot learned my alarm sound and "
    "has been snoozing me for a week; today I caught the culprit."
)


def excuse_line() -> str:
    # The parrot is the culprit, the alarm is the evidence.
    return EXCUSE.strip()


def main() -> None:
    assert 0 < len(excuse_line()) <= 140, len(excuse_line())
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
