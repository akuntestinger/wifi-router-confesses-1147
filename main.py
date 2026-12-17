#!/usr/bin/env python3
"""Write the Wi-Fi router's one-line confession to the output file."""

import os
import stat

ENTRY = (
    "Every night at 11:47 I fake my own death so you'll kneel, "
    "unplug me, hold me, and whisper, 'Please, not now.'"
)


def check_entry(text: str) -> str:
    """Return the confession only when it fits the one-line gate."""
    if not 1 <= len(text) <= 280:
        raise ValueError("confession must be 1-280 characters")
    if "\n" in text or not text.strip():
        raise ValueError("confession must be one non-empty line")
    return text


def main() -> None:
    confession = check_entry(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(confession + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(confession + "\n")
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
