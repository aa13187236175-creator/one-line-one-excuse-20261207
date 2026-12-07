#!/usr/bin/env python3
"""Write one excuse to /output/entry.txt.

Entry for make.fun's "One Line, One Excuse" bounty: one funny
sentence excusing another delay at a game studio.
"""

import os

# The excuse, in the studio's own crumbling voice: the delay, the
# absurd playtest finding, then the confession that the real boss
# fight is the shareholder call.
SETUP = "We're delaying the game again because playtesting revealed the final boss is easier than the settings menu,"
PUNCH = "and frankly so is explaining that to our shareholders."

LINE = SETUP + " " + PUNCH


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
