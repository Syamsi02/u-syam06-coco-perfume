"""DIY perfume recipe inspired by Coco Mademoiselle's public notes."""

import os

ENTRY = (
    "Weekend Coco, 10 ml spray. You need: perfumer's alcohol (or 95% "
    "vodka), essential oils, a small spray bottle, a teaspoon. "
    "1) Base first: 6 drops patchouli, 4 vetiver, 3 vanilla, 4 white "
    "musk oil in the bottle. "
    "2) Heart: 8 drops May rose, 6 jasmine, 3 lychee fragrance oil. "
    "3) Top: 10 drops Sicilian orange, 8 bergamot. "
    "4) Add 2 teaspoons alcohol, swirl gently, top up to 10 ml. "
    "5) Rest 48 hours in a dark cupboard, shake once a day, then spray. "
    "The twist: chill the bottle 10 minutes before first wear — the "
    "citrus sparkles like the original's opening, then rose and patchouli "
    "settle into that clean, expensive dry-down. Patch-test first."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
