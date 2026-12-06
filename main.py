"""The 2027 Chaos Forecast Open — one-line forecast entry.

Writes a single line (max 140 chars) forecasting how chaotic the 2027
economic crisis will be, to $MAKEFUN_OUTPUT_DIR/entry.txt.

The 27% figure is Fathom Consulting's published central case (Dec 2026):
the AI bubble bursts in Q2 2027 and the S&P 500 falls 27% year on year.
"""

import os

LINE = (
    "In Q2 2027 the S&P falls 27%, and the Houston food-bank queue is "
    "400 cars long, led by a man in a Tesla he bought flipping GPUs."
)

MAX_CHARS = 140


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
