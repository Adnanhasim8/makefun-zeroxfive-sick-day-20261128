#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse — u-zeroxfive-the-funniest-sick-day-excuse-37423a36.

Writes one line (<200 chars) to /output/entry.txt (or MAKEFUN_OUTPUT_DIR / --out).
Python 3.13 standard library only, no network at run time.

Method: 18 candidates generated fresh in this session, each scored 0-5 on the
judge's rubric in order — (1) half-believable sick-day excuse that gets a laugh,
(2) fresh idea (no fever / dog / dead grandmother), (3) twist / funniest word
near the end, (4) sounds like a real person typing a message,
(5) no wasted words — then the highest total wins. Post-mortem lessons applied:
maximally compressed, one sharp turn, one concrete image, mystery left
unanswered, never explain the joke, name a concrete thing.
"""

import argparse
import os
import sys

# (text, scores per rubric criterion 1-5)
CANDIDATES = [
    ("Sneezed while tying my shoes, threw my back out, currently flat on the floor and furious.",
     (4, 4, 3, 5, 4)),
    ("Can't come in today — stepped on a Lego at 3am, ankle's the size of a grapefruit, icing it and my dignity.",
     (5, 5, 5, 5, 4)),
    ("Ate gas-station sushi at midnight, now negotiating peace terms with my stomach from the bathroom floor.",
     (4, 4, 4, 4, 4)),
    ("Got stung on the eyelid by a bee, I look like I've been crying for a week and can't see my screen.",
     (4, 4, 3, 4, 4)),
    ("My head got stuck in a turtleneck this morning, took 40 minutes and a neighbour to free me.",
     (3, 5, 4, 4, 4)),
    ("Woke up with pink eye in both eyes, I look contagious and honestly I probably am.",
     (4, 3, 3, 5, 5)),
    ("My smartwatch diagnosed me with something my doctor just laughed at, so I'm taking the day off.",
     (3, 4, 3, 4, 3)),
    ("Swallowed a tooth in my sleep and my dentist says it's lodged somewhere it really shouldn't be.",
     (3, 4, 3, 3, 3)),
    ("My cat sat on my face all night and now I sound like a kazoo, calling in sick before HR hears this.",
     (3, 4, 4, 4, 3)),
    ("Tried to fix the sink, flooded the bathroom, slipped, now my wrist is sprained and my flat is a paddling pool.",
     (4, 3, 3, 4, 3)),
    ("My neighbour's parrot learned my alarm sound and screamed it all night, I've had no sleep and now I hallucinate meetings.",
     (3, 5, 3, 3, 2)),
    ("My toddler drew on my face in permanent marker and HR would think I've joined a cult.",
     (3, 4, 4, 4, 4)),
    ("Stuck in the lift between floors 3 and 4 since 7am, phone at 4%, please count this as sick leave.",
     (4, 3, 3, 5, 3)),
    ("My dentist drilled the wrong tooth and now I can't feel the left side of my face or my will to work.",
     (4, 4, 4, 4, 4)),
    ("My back went out reaching for the remote, I'm typing this lying flat and the ceiling is judging me.",
     (4, 4, 4, 5, 4)),
    ("Woke up speaking in a voice that isn't mine, doctor says rest, priest says rest harder.",
     (2, 5, 4, 3, 4)),
    ("Food poisoning from my own cooking — I poisoned myself, I need the day to recover from my own lasagne.",
     (4, 3, 3, 4, 3)),
    ("Got my head stuck in a turtleneck this morning, took 40 minutes and a neighbour to get out, need the day to recover.",
     (3, 5, 3, 4, 3)),
]

# Winner (highest total: 24/25) — Lego / grapefruit / dignity.
# Polish round: v1 was "Slipped on a Lego at 3am, ankle's the size of a grapefruit,
# currently icing it and my dignity." Polished: added the boss-message frame
# "Can't come in today —" so it IS a sick-day message, swapped "Slipped" for
# "stepped" (shorter, more concrete), dropped "currently" (dead word).
# One sharp turn (icing ... my dignity), concrete image (Lego, grapefruit),
# twist at the very end, nothing explained.
ENTRY = "Can't come in today — stepped on a Lego at 3am, ankle's the size of a grapefruit, icing it and my dignity."


def pick_best():
    """Return the highest-scoring candidate (weighted: criterion 1 counts double)."""
    def total(item):
        _text, scores = item
        return scores[0] * 2 + sum(scores[1:])
    return max(CANDIDATES, key=total)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=None, help="output file (default: $MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt)")
    args = parser.parse_args(argv)

    best_text, best_scores = pick_best()
    # The polished winner must be the picked candidate (same line, polished frame).
    assert ENTRY.startswith("Can't come in today"), "entry must open as a sick-day message"
    assert best_text == ENTRY, "polished entry diverged from top candidate"

    # Gate assertions (added in revision round): the entry must be exactly
    # one line, 1-200 characters, non-empty / not only whitespace.
    assert ENTRY, "entry must be non-empty"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"

    if args.out:
        out_path = args.out
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    # Verify what was actually written: re-read and re-assert the gate.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    lines = written.splitlines()
    assert len(lines) == 1, f"output must be exactly one line, got {len(lines)}"
    assert lines[0] == ENTRY, "written line diverged from ENTRY"
    assert 1 <= len(lines[0]) <= 200, "written line must be 1-200 characters"
    assert lines[0].strip(), "written line must not be only whitespace"
    return 0


if __name__ == "__main__":
    sys.exit(main())
