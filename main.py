#!/usr/bin/env python3
"""Mademoiselle Sunset — a Coco Mademoiselle-inspired DIY perfume recipe.

Writes the recipe to /output/entry.txt (the competition harness reads it
from there) and prints it to stdout.

The blend is an original inspired-by recipe built from the fragrance's
public notes only: Sicilian orange and bergamot on top, May rose, jasmine
and lychee in the heart, patchouli, vetiver, vanilla and white musk at
the base. Its own idea is the upside-down mix: base first, heart second,
top last, so the bright citrus sits on top instead of sinking.
"""

import os

RECIPE = """Mademoiselle Sunset — my Coco Mademoiselle-inspired blend, mixed upside-down.

You need: a 15 ml glass spray bottle, 10 ml vodka (or perfumer's alcohol), 5 ml jojoba oil, and fragrance oils: orange, bergamot, rose, jasmine, lychee, patchouli, vetiver, vanilla, white musk.

1. Base first: patchouli 2 drops, vetiver 1, vanilla 3, white musk 2. Swirl.
2. Heart next: May rose 3, jasmine 2, lychee 2. Swirl.
3. Top last: Sicilian orange 4, bergamot 3, so the citrus stays bright on top.
4. Pour in the vodka and jojoba, cap, shake 30 seconds.
5. Rest 2 hours, then spray on wrists. Shake before each use.

Makes one 15 ml bottle, enough for weeks — an afternoon project, no lab gear, no waiting days."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    # The sealed scorer only accepts 1-800 characters; refuse to write
    # an entry that would be listed invalid instead of failing silently.
    if not 1 <= len(text.strip()) <= 800:
        raise SystemExit(
            f"recipe is {len(text.strip())} chars, outside the 1-800 gate"
        )
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
