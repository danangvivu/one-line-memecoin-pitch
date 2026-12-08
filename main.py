#!/usr/bin/env python3
"""One-Line Memecoin Pitch: DoormanCoin — one line, written to /output/entry.txt.

First draft (LandlordCoin) LOST blind A/B 0-2 to this line: the judge found
LandlordCoin split into two separate jokes (rent raise, then elevator line),
while DoormanCoin pays off in a single first-read beat — the name IS the joke.

Lessons applied (see ~/workspace/makefun/improvement-notes.md):
- Lesson 164: the final beat must NOT reset the premise — the $5 charge
  recurs every walk-through; the loss stands.
- Lesson 169: ONE mechanism only — the doorman charges you to walk through
  your own door; "tips itself" and "$5 per walk-through" are the same joke.
- Lesson 172: the final beat is a visible action in the world (charging $5
  per walk-through), not text about text.
- Lesson 179: a named person (Ray) doing a specific thing at a specific
  place (the Plaza) + time (since 1998), ending with an ongoing cost.
- Lesson 181: one mechanism + one number ($5) that kills the excuse; the
  final beat IS the fact, not a comment on it.
"""
import os

LINE = "DoormanCoin ($DOOR): the only coin that tips itself \u2014 Ray at the Plaza has held the door since 1998 and now charges $5 every time you walk through it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
