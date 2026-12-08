#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You: write one line to /output/entry.txt.

The line is the houseplant's own performance review of its human. The
human waters it the way he answers texts: weeks late, all at once, then
surprised the plant is still drooping. The plant's verdict is that it
survives on sunlight and spite. The joke is a fresh observation, not the
familiar "forgot to water me" line told straight: the texting analogy
carries the neglect, the middle beat ("all at once") sets up the drowning,
and the punch lands in plant terms at the end. The line is 126 characters,
126 bytes, inside the 199 cap.

Writes the line exactly, with no trailing newline, atomically, so the file
is never left half-written.
"""
import os

LINE = ("He waters me like he answers texts: weeks late, all at once, "
        "then shocked I'm still drooping. I survive on sunlight and spite.")
OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    tmp_path = OUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp_path, OUT_PATH)


if __name__ == "__main__":
    main()
