---
name: humanforge
description: Anti-AI-look design intelligence. Use BEFORE building any website, landing page, dashboard or app UI, and when reviewing one that "looks AI-generated / generic / cheap". Picks one committed design direction, palette and type pairing from original catalogs, applies motion recipes and a human-designer checklist, and audits the result with the AI-look detector CLI.
---

# HumanForge — design that reads human-made

AI pages all look the same because the model reaches for the average:
purple→blue gradient, Inter, identical rounded cards, emoji icons,
"Elevate your workflow seamlessly". Human designers do the opposite:
they **commit to one direction** and let every choice serve it.

## Workflow (do this in order, before writing code)

1. **Name the direction.** Pick ONE from `references/directions.md`
   (42 directions, each with when/layout/type/motion/avoid).
   Say it out loud: "Direction: Editorial Broadsheet." If you cannot
   name the direction, you are about to make AI soup.
2. **Pick a palette with a point of view** from `references/palettes.md`
   (64 palettes as `--paper --ink --accent --muted --line` tokens).
   One accent. Never purple→blue. Never unthemed Tailwind defaults.
3. **Pair type** from `references/fonts.md` (44 pairings). Display face
   carries personality; text face carries reading. Include at least one
   pairing that fits the audience's script (Bangla/Arabic/Devanagari
   pairings are in the catalog).
4. **Lay out asymmetrically.** Left-align body copy. Vary section rhythm.
   Break one element out of the grid on purpose. Cards only when the
   content is genuinely card-shaped, and never 4+ identical ones.
5. **Write copy with a concrete noun or number** only this product could
   claim. Ban: elevate, seamless, unlock, supercharge, revolutionize,
   cutting-edge, game-changer, delve, "in today's fast-paced world".
6. **Motion with a reason** — see `references/motion.md`. Reveal,
   feedback, or storytelling. If none applies, no motion. Stillness is
   a design choice humans make; AI animates everything.
7. **Audit before shipping.** Run the detector on the built page:

   ```bash
   python -m humanforge audit path/to/index.html --min-score 70
   ```

   Fix every finding or consciously accept it with a reason. Then walk
   `references/checklist.md` top to bottom.

## Hard rules

- No purple→blue gradients. No gradient headline text.
- Emoji are not icons. One real icon set, one stroke weight, or none.
- No fake logos, fake stats, fake testimonials, lorem ipsum.
- Radius and shadow are hierarchy, not decoration on every surface.
- Centre alignment is for short hero lines only.
- Real content in every slot; if content doesn't exist yet, design
  fewer sections, not emptier ones.
- Check 360px mobile before calling it done.

## CLI (optional, zero dependencies, Python 3.9+)

```bash
python -m humanforge directions --tag fintech
python -m humanforge recipe editorial
python -m humanforge palettes --mood dark
python -m humanforge fonts
python -m humanforge checklist
python -m humanforge audit index.html --json
```
