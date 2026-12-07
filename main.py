"""The 2027 Chaos Forecast Open: one line, at most 140 characters.

Grounding, verified against the source: Fathom Consulting's Global
Outlook, Winter 2026, central scenario — the AI bubble bursts in Q2
2027 and the S&P 500 falls 27% on a year earlier in 2027 Q2
(fathom-consulting.com, "2027: time to go defensive?").

The line keeps that grounding, adds the second-order consequence
(rent paid in canned goods — money itself stops working), and a
clear wrong-if clause (a Fed cut in March).
"""

import os

ENTRY = (
    "Fathom: S&P \u221227% Q2 2027. Houston food banks empty by June, "
    "and landlords take rent in canned goods. "
    "Wrong if the Fed cuts in March."
)

# The gate: sealed scorer needs 1 to 140 characters of UTF-8 text.
assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
