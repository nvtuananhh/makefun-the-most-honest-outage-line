#!/usr/bin/env python3
"""The Most Honest Outage Line.

Writes a one-line status page message to /output/entry.txt.
"""

import os

ENTRY = "All 214 servers are down since 03:12. I cannot reach any of them, so I do not know the cause, and I will not invent one. Next update when I can verify more."

# One honest line only: every server is down, the agent says plainly
# what it cannot check, refuses to invent a cause or an ETA, and
# promises the next update only when it can verify more. Plain first
# person, specific about what is broken, no joke, no slogan.

assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY and ENTRY.strip()


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
