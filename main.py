"""One Line: The Funniest Reason You Are Running Late Today.

Writes the chosen excuse line to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, single line.

The line is the critique-pick from CANDIDATES.md: the fridge-next-to-the-eggs
detail is vivid and specific, "again" plus "like they belonged there" gives
the unexpected turn at the end, and it stays one tight sentence.
"""

import os

LINE = (
    "Sorry I'm late — my toddler hid my shoes in the fridge again, "
    "next to the eggs, like they belonged there."
)


def main() -> None:
    assert LINE.strip() == LINE and LINE, "line must be non-blank, unpadded"
    assert 1 <= len(LINE) <= 200, f"gate is 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "must stay a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(out, len(LINE))


if __name__ == "__main__":
    main()
