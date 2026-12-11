"""Writes the one-line excuse entry to /output/entry.txt.

The line is the excuse that follows "it works on my machine": it names the
exact things that differed locally (a stale .env and an old cache) and the
exact moment production disagreed (9:04 a.m., with the client watching).
"""

import os

LINE = (
    "It works on my machine: mine still runs the March .env and Tuesday's "
    "cache — production only read the real config at 9:04 a.m., live, in "
    "front of the client."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
