# Motion recipes

Motion is punctuation. AI pages animate everything at 300ms ease-out;
humans animate one thing, for a reason, with a duration that matches
the weight of the element.

## The three legitimate reasons

1. **Reveal** — content arrives in reading order (stagger 40–80ms,
   translate ≤16px, opacity, no bounce unless the brand is playful).
2. **Feedback** — the interface answers a touch within 100ms
   (button press scale .98, copy → "Copied", toggle slide).
3. **Storytelling** — scroll drives a transformation that explains
   (parts assemble, a line draws a route, a number counts to a real stat).

Everything else is decoration. Delete it.

## Recipes

| Recipe | Spec | Fits |
|---|---|---|
| Editorial rise | opacity 0→1, y 12px→0, 500ms cubic-bezier(.2,.7,.2,1), stagger 60ms | Broadsheet, Nordic, Clinic |
| Rule draw | scaleX 0→1 from left, 700ms, on scroll into view | Editorial, Legal, Architecture |
| Type slide | headline lines clip-reveal upward, 600ms, stagger 90ms | Swiss Poster, Fashion, Drop |
| Image unmask | clip-path inset(0 0 100% 0)→inset(0), 900ms | Gallery, Darkroom, Fashion |
| Counter | count to the real number once, 1200ms, tabular numerals | Ledger, Observatory, Mission |
| Marquee | linear infinite, 20–40s, pause on hover, duplicate content aria-hidden | Brutalist, Market, Record Store |
| Magnetic button | translate toward cursor ≤6px, spring back | Agency, Portfolio (one CTA only) |
| Stitch line | SVG stroke-dashoffset draw along a seam path | Atelier, Field Notes |
| Spotlight | radial highlight follows pointer, opacity ≤.08 | Jazz Club, Darkroom |
| Squash button | scale(1,.92) 80ms on press, overshoot release | Toybox, Notebook |

## Rules

- Respect `prefers-reduced-motion`: replace movement with opacity.
- Never animate layout properties in a loop; transform/opacity only.
- One hero motion per page. If everything moves, nothing is noticed.
- Durations: feedback 80–150ms, reveal 400–700ms, storytelling
  scroll-linked. Anything at exactly 300ms everywhere reads generated.
- Easing with character: cubic-bezier(.2,.7,.2,1) for entrances,
  ease-in for exits. Bounce/elastic only for playful brands.
