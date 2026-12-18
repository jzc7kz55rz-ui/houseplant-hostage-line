"""A houseplant's one-line complaint.

The plant was moved six inches in the name of better
light, then left behind closed blinds for a month.
That gap between the owner's intention and the actual
care is what turns a houseplant into a hostage.
The leaves detail keeps the image visual and specific.
The program below simply writes the line to entry.txt,
after checking it fits the competition's character gate.
"""

import os

ENTRY = "You moved me six inches for 'better light,' then closed the blinds for a month — I'm not a plant anymore, I'm a hostage with leaves."
MAX_CHARS = 160  # the gate accepts 1..160 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
