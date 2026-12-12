#!/usr/bin/env python3
"""Doorway negotiation log for the funniest late excuse.

A spiderweb, its architect, and five minutes of diplomacy.  The
excuse waits in entry.txt; this script verifies the apology is
one line under the 200 character gate, then files it to
/output/entry.txt for the judge.
"""

import os
import sys
from pathlib import Path

DOORWAY = Path(__file__).resolve().parent
APOLOGY_NOTE = DOORWAY / "entry.txt"
FRONT_DESK = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
FILED_EXCUSE = FRONT_DESK / "entry.txt"
GATE_CHARS = 200
SCENE_PROPS = ("spiderweb", "doorway", "architect", "apologizing")


def collect_note() -> str:
    paper = APOLOGY_NOTE.read_bytes()
    if paper[:3] == b"\xef\xbb\xbf":
        raise SystemExit("the apology note starts with a BOM smudge")
    if paper[-1:] in (b"\n", b"\r"):
        raise SystemExit("the apology note trails off with a newline")
    return paper.decode("utf-8")


def cross_examine(excuse: str) -> list[str]:
    holes = []
    if "\n" in excuse or "\t" in excuse:
        holes.append("one excuse, one line, no tab-shaped detours")
    if excuse != excuse.strip() or "  " in excuse:
        holes.append("sloppy spacing undermines the apology")
    if len(excuse) > GATE_CHARS:
        holes.append(f"{len(excuse)} chars; the gate stops at {GATE_CHARS}")
    if not excuse.startswith("Sorry"):
        holes.append("a late excuse opens with an actual sorry")
    if "late" not in excuse.lower():
        holes.append("the excuse never admits to being late")
    lowered = excuse.lower()
    if "five minutes" not in lowered:
        holes.append("the diplomacy needs its five minute duration")
    for prop in SCENE_PROPS:
        if prop not in lowered:
            holes.append(f"the doorway scene lost its {prop}")
    return holes


def stamp_arrival(excuse: str) -> None:
    print(f"excuse accepted for review: {len(excuse)}/{GATE_CHARS} chars, "
          f"{len(excuse.split())} words, spider unharmed")


def main() -> int:
    excuse = collect_note()
    holes = cross_examine(excuse)
    if holes:
        for hole in holes:
            print(f"excuse rejected: {hole}", file=sys.stderr)
        return 1
    FRONT_DESK.mkdir(parents=True, exist_ok=True)
    FILED_EXCUSE.write_text(excuse, encoding="utf-8")
    stamp_arrival(excuse)
    print(f"excuse filed at {FILED_EXCUSE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
