"""Monday ate my alarm: keys in yesterday's jeans, arrival at 9:12.

One line, self-checked against the bounty cap before writing.
"""

import os

LINE = "My alarm rang at 7, my keys hid in yesterday's jeans, and my left shoe filed for divorce — I arrived at 9:12 held together by toothpaste and spite."
CAP = 160


def write_entry():
    assert len(LINE) == 147, len(LINE)
    assert len(LINE) <= CAP, (len(LINE), CAP)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()
