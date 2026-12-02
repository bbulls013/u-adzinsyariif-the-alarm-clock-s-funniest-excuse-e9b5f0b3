#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — one-liner entry.

Writes a single excuse line spoken by the alarm clock to
/output/entry.txt. Deterministic, standard library only.
"""

from pathlib import Path

ENTRY = "I rang in your dream — you were up, dressed, weirdly early. I wasn't ruining that."


def output_path() -> Path:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    path = output_path()
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
