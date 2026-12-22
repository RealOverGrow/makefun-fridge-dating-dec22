"""Your Fridge Writes Your Dating Profile: one line to entry.txt.

Gate: exactly one funny line, the dating profile the fridge would write
based on what is inside it. Delivery: write $OUTPUT_DIR/entry.txt
(default /output); print-only is not delivery (Lesson 41).
Canonical shame scene first (2 AM, fourth opening, shredded cheese),
counted history, numbered contents, last clause an action the fridge
takes -- never a summary (Lessons 44 and 53).
"""

import os

LINE = (
    "Marked 'taken' by his own fridge: 214 nights he's opened me a 4th "
    "time at 2 AM to eat shredded cheese by the handful over 3 mustards, "
    "1 egg and March's Tupperware, so I hid the cheese."
)


def main():
    assert LINE == LINE.strip(), "no leading/trailing space"
    assert "\n" not in LINE and "\r" not in LINE, "exactly one line"
    assert LINE.isascii(), "ASCII only, so chars equal bytes"
    assert 1 <= len(LINE) <= 200, f"gate 1-200 chars, got {len(LINE)}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
