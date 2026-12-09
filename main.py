# SPDX-License-Identifier: MIT
"""Describe Your Cat in One Line.

Writes one line (<=200 characters) describing a specific cat to
/output/entry.txt: looks, behaviour, and crimes, specific enough that
no other cat could wear it.

The cat: Miko, an orange tabby with one ear folded like a dumpling.
His 4 a.m. ritual is sitting on his owner's face, purring like a
broken motorbike, and his signature crime is shoving the morning
coffee off the desk just to watch it fall.
"""

import os

ENTRY = (
    "My orange tabby Miko, one ear folded like a dumpling, wakes me at "
    "4 a.m. by sitting on my face, purring like a broken motorbike, "
    "then shoves my coffee off the desk just to watch it fall."
)


def main() -> None:
    if len(ENTRY) > 200:
        raise ValueError(f"entry is {len(ENTRY)} characters, over the 200 limit")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
