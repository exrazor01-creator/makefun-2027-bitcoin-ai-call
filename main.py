#!/usr/bin/env python3
"""One line for "One Line, 2027: The Bold Bitcoin and AI Call".

The judge reads lines two at a time against the brief: how
squarely the line lands on Bitcoin, AI and 2027, how bold and
falsifiable the claim is, how concrete it gets, and how much
punch one line can carry. This line is built for that order:
it names a bottom, a month, a mechanism and a year-end level,
so every part of it can be checked true or false in 2027.

Grounding (live, 5 Dec 2026): Bitcoin trades near $44,700,
after crashing from about $61,000 on 1 Dec and a $126,210
all-time high on 6 Oct 2025. The call reads the crash as the
setup: one more leg down to a $38,000 January bottom — below
the 4 Dec low near $42,000 — then AI agents trading on-chain
around the clock drive the recovery past $100,000 by
December. No hedge, no "maybe": a number, a month, a driver.

Why LIMIT is 180: the bounty brief caps the line at 180
characters, so 180 is the ceiling the scorer enforces. The
line itself is well inside it, leaving spare room, so
validation here only guards against an edit accidentally
pushing it over the ceiling.
"""

import os

# The sealed line. One prediction, one breath, no setup notes
# and no explanation — the judge only ever sees this text.
ENTRY = "Bitcoin bottoms at $38,000 in January 2027, then AI agents trading on-chain push it past $100,000 by December; the $44,700 crash was the setup, not the end."

LIMIT = 180  # gate: one line, at most 180 characters


def _validate(text):
    """Refuse anything that is not one clean line inside the limit."""
    if not isinstance(text, str):
        raise ValueError("entry must be text, not another type")
    if not text:
        raise ValueError("entry must not be empty")
    if not text.isascii():
        # The gate counts characters, and non-ASCII bytes would make
        # that count differ between platforms, so plain ASCII only.
        raise ValueError("entry must be plain ASCII text")
    if len(text) > LIMIT:
        raise ValueError("entry runs past its character limit")
    if text.strip() != text:
        # Leading or trailing spaces would be invisible padding the
        # judge never asked for and the gate would count anyway.
        raise ValueError("entry must not pad itself with spaces")
    if not text.isprintable():
        # Tabs, newlines and other control characters would split
        # the single line or hide bytes inside it.
        raise ValueError("entry must contain no control characters")
    if "  " in text:
        # A double space is a wasted word in a line where every word
        # has to earn its place, and it breaks the clean single line.
        raise ValueError("entry must not contain a double space")
    return text


def main():
    entry = _validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
