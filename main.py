#!/usr/bin/env python3
"""Midnight pantry rescue recipe card, written to /output/entry.txt.

Stdlib-only entrypoint: the card lives below as one string, gets checked
against the character gate, and is written out exactly as judged.
"""
import os

CARD = '12:47 A.M. CHILI-CRISP PEANUT NOODLES — serves 1\n\nYou need: 85 g instant ramen or spaghetti; 30 g peanut butter (2 heaped tbsp); 15 ml soy sauce; 10 ml rice vinegar or lime juice; 8 g chili crisp; 5 g sugar; 1 small garlic clove, grated; 50 g frozen peas; 1 egg, optional but encouraged.\n\n1. Boil noodles in 600 ml water; peas in for the last 60 seconds. Before draining, save 80 ml of the cloudy water — that starch is the sauce trick.\n2. In your bowl, whisk peanut butter, soy, vinegar, chili crisp, sugar and garlic into a stiff paste.\n3. Splash in 60 ml hot noodle water a little at a time, whisking until glossy, like warm tahini. Too thick? Add the rest 10 ml at a time.\n4. Drop drained noodles in; toss 30 seconds until every strand shines. Fry the egg; park it on top.\n5. Taste: more vinegar if flat, more chili if still half asleep.\n\nPro tip: ratio 2:1:1 — peanut : soy : acid. Memorise it: any midnight noodle or rice becomes dinner.'

MAX_CHARS = 1000
OUT = "/output/entry.txt"


REQUIRED = ("CHILI-CRISP PEANUT NOODLES", "You need:", "Pro tip: ratio 2:1:1")


def main():
    text = CARD.strip() + "\n"
    missing = [part for part in REQUIRED if part not in text]
    if missing:
        raise SystemExit(f"recipe card lost a section: {missing}")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"recipe card is {len(text)} chars, outside the 1-{MAX_CHARS} gate"
        )
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUT} ({len(text)} chars)")


# Written for the cook already in pyjamas. No shop trip.
if __name__ == "__main__":
    main()
    print("rescue card ready — pyjamas stay on")
