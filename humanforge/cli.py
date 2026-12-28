"""HumanForge CLI: audit pages for AI-look, browse the design catalog."""
from __future__ import annotations

import argparse
import json
import sys

from . import catalog
from .detector import audit, verdict

CHECKLIST = [
    "One direction chosen and named before any code was written",
    "Palette has a point of view (not purple→blue, not default Tailwind)",
    "Display type has character; body type is quiet and readable",
    "Layout is asymmetric somewhere on purpose",
    "No identical card repeated 4+ times without variation",
    "Emoji are not doing the job of icons",
    "Copy contains a concrete noun/number only this product could claim",
    "One accent colour; emphasis by size/weight before colour",
    "Motion has a reason (reveal, feedback, storytelling) — or is absent",
    "Real content in every slot (no lorem, no fake logos, no fake stats)",
    "Mobile 360px checked: nothing centred-by-default, tap targets ≥44px",
    "A human could describe this page in one sentence that fits no other site",
]


def _audit(args) -> int:
    if args.file == "-":
        source = sys.stdin.read()
    else:
        with open(args.file, encoding="utf-8", errors="replace") as fh:
            source = fh.read()
    report = audit(source)
    if args.json:
        print(json.dumps(report.to_dict(), indent=2))
    else:
        print(f"Human score: {report.score}/100  (grade {report.grade})")
        print(verdict(report.score))
        if report.findings:
            print("\nTells found:")
            for f in report.findings:
                print(f"  -{f.penalty:<3} {f.rule}: {f.detail}")
                print(f"       fix: {f.fix}")
        else:
            print("\nNo AI-design tells found. Suspiciously human.")
    return 0 if report.score >= args.min_score else 1


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="humanforge",
        description="Anti-AI-look design intelligence: audit pages, "
                    "pick a direction, palette and type pairing.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("audit", help="score an HTML file for AI-design tells")
    p.add_argument("file", help="HTML file, or - for stdin")
    p.add_argument("--json", action="store_true")
    p.add_argument("--min-score", type=int, default=0,
                   help="exit 1 below this score (for CI)")

    p = sub.add_parser("directions", help="list design directions")
    p.add_argument("--tag", help="filter, e.g. agency, fintech, music")

    p = sub.add_parser("recipe", help="full recipe for one direction")
    p.add_argument("name", help="part of the direction name, e.g. editorial")

    p = sub.add_parser("palettes", help="list palettes as CSS tokens")
    p.add_argument("--mood", choices=["light", "warm", "dark", "bold"])

    sub.add_parser("fonts", help="list font pairings")
    sub.add_parser("checklist", help="the human-designer checklist")

    args = parser.parse_args(argv)

    if args.cmd == "audit":
        return _audit(args)
    if args.cmd == "directions":
        for d in catalog.directions(args.tag):
            print(f"{d['name']:<26} [{d['tags']}]  {d['when']}")
        return 0
    if args.cmd == "recipe":
        d = catalog.find_direction(args.name)
        if not d:
            print(f"No direction matching '{args.name}'. "
                  "Try: humanforge directions", file=sys.stderr)
            return 2
        for key in ["name", "tags", "when", "layout", "type", "motion", "avoid"]:
            print(f"{key.capitalize():<8} {d[key]}")
        return 0
    if args.cmd == "palettes":
        for p in catalog.palettes(args.mood):
            print(f"/* {p['name']} */")
            print(f":root{{--paper:{p['paper']};--ink:{p['ink']};"
                  f"--accent:{p['accent']};--muted:{p['muted']};--line:{p['line']}}}")
        return 0
    if args.cmd == "fonts":
        for f in catalog.fonts():
            print(f"{f['name']:<22} {f['display']}  +  {f['text']}   ({f['note']})")
        return 0
    if args.cmd == "checklist":
        for i, item in enumerate(CHECKLIST, 1):
            print(f"[ ] {i:>2}. {item}")
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
