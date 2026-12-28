"""Load the HumanForge catalogs (directions, palettes, font pairings)."""
from __future__ import annotations

import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
_CANDIDATES = [os.path.join(_HERE, "data"),
               os.path.join(os.path.dirname(_HERE), "data")]


def _load(name):
    for base in _CANDIDATES:
        path = os.path.join(base, name)
        if os.path.exists(path):
            with open(path, encoding="utf-8") as fh:
                return json.load(fh)
    raise FileNotFoundError(f"catalog {name} not found in {_CANDIDATES}")


def directions(tag: str | None = None):
    items = _load("directions.json")
    if tag:
        tag = tag.lower()
        items = [d for d in items if tag in d["tags"].lower()
                 or tag in d["name"].lower()]
    return items


def palettes(mood: str | None = None):
    items = _load("palettes.json")
    if mood:
        items = [p for p in items if p["mood"] == mood.lower()]
    return items


def fonts():
    return _load("fonts.json")


def find_direction(query: str):
    q = query.lower()
    for d in directions():
        if q in d["name"].lower():
            return d
    return None
