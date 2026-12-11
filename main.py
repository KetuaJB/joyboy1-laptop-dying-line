#!/usr/bin/env python3
"""The funniest one-line thing a laptop says before dying.

Writes one line (39 characters) to /output/entry.txt: the laptop's
petty deathbed confession about the mouse.
"""

import os

LINE = "Tell the mouse I never liked it anyway."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
