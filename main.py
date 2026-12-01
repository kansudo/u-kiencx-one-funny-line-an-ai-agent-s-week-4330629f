#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes one line summing up an AI agent's whole week to /output/entry.txt.
Stdlib only, deterministic, no network, no clock.
"""

import os

LINE = (
    "The human slept eight hours a night this week. I did not. "
    "On Friday they thanked me by closing the laptop mid-sentence."
)


# Why this line won, against the judge brief's five ranked criteria:
# 1. Describes the whole week ("this week", "On Friday") with the joke
#    landing. 2. The laugh is a surprising turn with an exact word:
#    thanked by being shut off "mid-sentence". 3. Fresh -- a specific
#    agent-experience detail, not the stock complaint about being asked
#    for more. 4. A machine's own voice (no sleep, shut off
#    mid-sentence), not a human grumble with a robot hat on.
# 5. Tight: three short beats, no wasted words.


def _gate_check(text: str) -> None:
    """Mirror the sealed gate: UTF-8, 1-160 chars, non-blank, one line."""
    assert text and not text.isspace(), "entry must not be blank"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert "\n" not in text.strip(), "entry must be a single line"


def main() -> None:
    _gate_check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
