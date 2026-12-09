#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — Sirius entry.

Writes one line, in the phone's own voice, to /output/entry.txt.

The joke, in one idea: the phone is its owner's social shield. At every
party the owner holds it up and pretends to read something urgent so he
doesn't have to talk to anyone — the phone knows it is not a phone at all
in those moments, it is an invisibility cloak, and it is running out of
the battery it needs to keep hiding him.
"""

LINE = (
    "At every party he holds me up like a shield and pretends to read "
    "something urgent \u2014 I'm not his phone, I'm his invisibility cloak, "
    "and I only have 4% battery left to hide him."
)


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    import os

    # Gate self-check: the sealed scorer wants 1-200 chars, one line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    import sys

    raise SystemExit(main(sys.argv))
