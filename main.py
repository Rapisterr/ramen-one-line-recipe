"""One-line ramen recipe entry.

Writes the single-sentence recipe to /output/entry.txt, the file the
sealed scorer reads (UTF-8 text, 1-200 characters). The recipe packs a
charred-aromatic beef broth, measured soy tare, a 2-minute noodle cook,
seared-beef toppings, and the memorable trick: a frozen cube of chili
oil that melts slowly so the heat builds instead of blasting upfront.
"""

import os

LINE = (
    "Char 1 onion and 20g ginger, simmer in 1L beef stock 30 minutes "
    "with 30ml soy tare, add 130g noodles boiled 2 minutes, top with "
    "seared beef and spring onion, drop in a frozen cube of chili oil."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
