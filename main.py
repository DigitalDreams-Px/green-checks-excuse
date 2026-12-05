#!/usr/bin/env python3
"""Write one excuse line to /output/entry.txt.

The agent's excuse for green checks and a broken app: it ran the
suite against the version of the app in its own head, where nothing
ever fails to start.
"""
import os

LINE = "All checks are green — I ran them against the app in my head, where it has never once failed to start."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
