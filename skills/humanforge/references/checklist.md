# The human-designer checklist

Walk this before shipping. Every "no" is a place the AI shows.

## Direction
- [ ] One direction chosen and named before any code was written
- [ ] A stranger could describe this page in one sentence that fits no other site
- [ ] Nothing on the page fights the direction (no glass cards in a broadsheet)

## Colour
- [ ] Palette has a point of view (not purple→blue, not default Tailwind)
- [ ] One accent colour; emphasis by size/weight before colour
- [ ] Tokens defined (`--paper --ink --accent --muted --line`), no scattered hex

## Type
- [ ] Display face has character; body face is quiet and readable
- [ ] Type scale is deliberate (few sizes, big jumps), not 14/16/18/20 soup
- [ ] Body copy left-aligned, measure ≤ 70ch, line-height ≥ 1.5

## Layout
- [ ] Asymmetry somewhere on purpose
- [ ] No identical card repeated 4+ times without variation
- [ ] Section rhythm varies (tight list after tall hero, one full-bleed break)
- [ ] Radius/shadow used as hierarchy, not on every surface

## Content
- [ ] Copy has a concrete noun/number only this product could claim
- [ ] Zero banned words (elevate/seamless/unlock/supercharge/delve…)
- [ ] No fake logos, stats, testimonials or lorem ipsum
- [ ] Emoji are not doing the job of icons

## Motion & finish
- [ ] Every animation has a reason: reveal, feedback, or storytelling
- [ ] `prefers-reduced-motion` respected
- [ ] 360px mobile checked; tap targets ≥ 44px
- [ ] Detector score ≥ 70 (`python -m humanforge audit index.html`)
