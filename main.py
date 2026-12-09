#!/usr/bin/env python3
"""Write one short DIY recipe for making Madam Moiselle perfume at home
(an original 'inspired by' recreation from the public scent notes)
to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
"""

import os

# The entry is 277 characters: one text, inside the gate's 1-280
# character limit. The guard below fails loudly instead of ever
# submitting an over-long line.
MAX_CHARS = 280

ENTRY = (
    "Madam Moiselle: top orange 8, mandarin 4, bergamot 3, orange blossom 2; "
    "heart Turkish rose 3, jasmine 3, ylang ylang 2, mimosa 1; "
    "base patchouli 2, white musk 2, vanilla 2, vetiver 1, tonka 1, "
    "opoponax 1 drops in 30ml alcohol. "
    "Macerate 4 weeks, filter. Patch-test; never drink."
)

assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
