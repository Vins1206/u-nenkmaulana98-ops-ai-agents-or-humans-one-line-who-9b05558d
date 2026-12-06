#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes exactly one line to /output/entry.txt answering: by the end
of 2027, who earns more — AI agents or humans?

The pick: HUMANS. The reason is a concrete legal mechanism, not a
slogan: an AI agent cannot sign a contract, open a bank account, or
be sued, so every dollar an agent earns lands, by law, in a human's
pocket. That is the sharpest, most distinctive angle in the field —
most entries will say agents win by working 24/7 for pennies; this
line says the money still has to belong to someone who can own it.

Gate: UTF-8, 1-280 characters, one line, no trailing newline.
Pure Python 3.13 standard library, deterministic, no network.

Candidates drafted (all one line, all under 280 chars):
  A. AI wins by cloning itself ten thousand times and never asking
     for a raise — the obvious 24/7 take, likely repeated across
     the field, so it loses on originality.
  B. HUMANS win on legal ownership (chosen): agents cannot sign,
     bank, or be sued, so the money lands in a human's pocket.
  C. AI wins on micro-fees, a penny from a billion tiny jobs.
  D. Humans win on margin: agents do the work, humans keep it.
  E. AI wins on cost arbitrage, $20-a-month vs $5,000-a-month.
B wins: the clearest side, the most concrete mechanism (three
specific legal incapacities), and the one angle the field is
least likely to have taken.
"""

import os

ENTRY = (
    "Humans earn more by 2027: AI agents can't sign a contract, "
    "open a bank account, or be sued \u2014 so every dollar an agent "
    "earns lands, by law, in a human's pocket."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, f"entry must be 1-280 chars, got {len(line)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
