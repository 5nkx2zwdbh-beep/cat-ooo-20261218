#!/usr/bin/env python3
"""Cat's Out-of-Office: the auto-reply a cat sets while its human
is on vacation. One short funny line, written from the cat's point
of view: the human is gone, the bowl is the emergency, and every
incoming email is a thing to be knocked off the desk. Gemini gave
a candidate round on 2026-12-18; this final line was rewritten by
hand to keep the tuna bribe and the couch threat in one breath.
Hand-written 2026-12-18; checked locally for length and one line.
The tuna clause is the bribe that makes the threat negotiable.
"""
import os
from pathlib import Path

# The joke needs three beats: human away, cat in charge, bribe.
LINE = ("Out of office: my human is on vacation, I am in charge, "
        "and all emails will be pushed off the desk unless tuna is provided.")


def check_line(line):
    # One line only, short enough to read at a glance.
    assert "\n" not in line
    assert len(line) <= 180, len(line)
    # It must sound like a cat, not an office worker.
    assert "tuna" in line and "pushed off the desk" in line
    return line


def main():
    text = check_line(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
