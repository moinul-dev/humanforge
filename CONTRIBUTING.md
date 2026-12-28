# Contributing

Welcome. Three kinds of contribution help most:

1. **A new direction** — add it to `tools/generate_catalog.py`
   (name, tags, when, layout, type, motion, avoid), run the generator,
   and make sure `avoid` names the AI cliché it refuses.
2. **A detector rule** — a tell you can spot in AI pages, with a fix a
   human would actually apply. Add a test proving it fires.
3. **A palette or pairing** — especially for scripts/regions the
   catalog under-serves.

Rules: everything original (no copying other catalogs), tests pass
(`python -m pytest tests -q` or run the test functions directly),
and the human example must keep scoring ≥ 85.
