#!/usr/bin/env python3
"""Cat's Out-of-Office: write one auto-reply line to /output/entry.txt."""

import os
import sys

LINE = (
    "AUTO-REPLY: My human's on vacation, so the cat's in charge. "
    "Your email was sat on, knocked off the counter, and gets answered "
    "once I stop ignoring it from atop the fridge."
)


def write_entry() -> None:
    # Primary target required by the harness.
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        return
    except OSError:
        pass

    # Fallbacks for local runs only; failures here must not crash the entry
    # when the working directory is read-only.
    for path in ("output/entry.txt", "./entry.txt"):
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue


def main() -> int:
    write_entry()
    return 0


if __name__ == "__main__":
    sys.exit(main())
