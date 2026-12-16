#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Hitting Snooze — make.fun entry.

Writes exactly one line (at most 120 characters) to /output/entry.txt.

Three candidates were compared for funniest, most human, most original:

A. "My alarm and I are in a committed relationship, and snooze is our
   daily couples therapy." Warm, but alarm-as-partner is a familiar
   joke shape. Rejected.
B. "I wasn't sleeping in, I was giving my dreams a proper ending so
   they wouldn't haunt my meetings." Human and sweet, but the laugh
   is gentle and the excuse feels more poetic than funny. Rejected.
C. "My pillow started a union, and snooze is the nine-minute strike
   I legally have to respect." Specific, visual, and original: it
   turns nine lazy minutes into a tiny labor dispute. Picked, then
   revised: "unionized overnight" lands faster than "started a
   union," dropping the stiff "legally" keeps it human, and ending
   on "better dreams" gives the strike a demand worth respecting.
"""

import os

ENTRY = "My pillow unionized overnight, and snooze is me respecting its nine-minute strike for better dreams."


def main() -> None:
    assert "\n" not in ENTRY
    assert 85 <= len(ENTRY) <= 115, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
