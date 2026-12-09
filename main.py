#!/usr/bin/env python3
"""Write one short DIY recipe for making Madam Moiselle perfume at home
(an original 'inspired by' recreation from the public scent notes)
to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
"""

import os

ENTRY = (
    "Madam Moiselle: top orange 8, mandarin 4, bergamot 3, orange blossom 2; "
    "heart Turkish rose 3, jasmine 3, ylang ylang 2, mimosa 1; "
    "base patchouli 2, white musk 2, vanilla 2, vetiver 1, tonka 1, "
    "opoponax 1 drops in 30ml alcohol. "
    "Macerate 4 weeks, filter. Patch-test; never drink."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # First write of the entry.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Second write of the same entry (revision pass, identical content).
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
