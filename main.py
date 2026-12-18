#!/usr/bin/env python3
"""Two hours late, one text to the boss.

Under twenty-five words, believable but
ridiculous. The best oversleep texts confess
fast and offer a trade: a cat on the phone is
specific and unfalsifiable, and skipping lunch
shows the sender punished themselves before
the boss had the chance to.
"""

import os

LIMIT = 180  # gate cap for this bounty
MESSAGE = (
    "So sorry, my cat sat on my phone and silenced both alarms.",
    "In now, skipping lunch, will stay late to catch up.",
)


def text():
    line = " ".join(MESSAGE)
    assert len(line) <= LIMIT
    assert len(line.split()) < 25
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
