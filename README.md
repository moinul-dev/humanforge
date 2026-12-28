<p align="center">
  <img src="assets/banner.svg" alt="HumanForge — anti-AI-look design intelligence" width="100%">
</p>

<p align="center">
  <a href="https://github.com/moinul-dev/humanforge/actions/workflows/ci.yml"><img src="https://github.com/moinul-dev/humanforge/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <img src="https://img.shields.io/badge/licence-MIT-b3402a" alt="MIT">
  <img src="https://img.shields.io/badge/dependencies-zero-b3402a" alt="Zero dependencies">
  <img src="https://img.shields.io/badge/works_with-Claude_Code_·_Codex_·_Cursor-1c1917" alt="Works with Claude Code, Codex, Cursor">
</p>

# HumanForge

**AI websites all look the same. You know the look:** purple→blue
gradient, Inter everywhere, six identical rounded cards with emoji
icons, and a headline about elevating your workflow seamlessly.

HumanForge is the opposite habit, packaged for your AI coding agent:

1. **Commit to one design direction** — 42 original directions
   (Editorial Broadsheet, Swiss Poster, Darkroom, Neo-Bank Ledger…),
   each with when-to-use, layout, type, motion, and what to avoid.
2. **Pick a palette with a point of view** — 64 palettes as ready CSS
   tokens (`--paper --ink --accent --muted --line`).
3. **Pair type like a designer** — 44 pairings, including Bangla,
   Arabic and Devanagari editorial pairs most catalogs forget.
4. **Audit the result** — an AI-look detector CLI that scores any page
   0–100 for generic-AI tells and tells you exactly what to fix.

No star promises, no "agency-level in one prompt" claims. Just a
catalog, a checklist, and a detector that keeps your agent honest.

## 30-second demo

```bash
git clone https://github.com/moinul-dev/humanforge
cd humanforge
python -m humanforge audit examples/ai-look.html   # the template look
python -m humanforge audit examples/human.html     # same product, human direction
```

```text
Human score: 24/100  (grade F)
Textbook AI template. Start from a direction, not a prompt.

Tells found:
  -14  purple-blue-gradient: purple→blue gradient, the #1 AI-design fingerprint
       fix: Choose a palette with a point of view (see `humanforge palettes`).
  -14  generic-ai-copy: AI copy clichés: elevate, seamless, unlock, supercharge…
       fix: Write what the thing literally does, for whom, with one concrete number.
  -12  emoji-icons: 7 emoji used as UI icons
       fix: Replace with one icon set at one stroke weight, or typographic marks.
  …
```

The human-direction version of the same page scores **100/100**.
Zero dependencies. Python 3.9+ standard library only.

## Use it as an agent skill

Copy `skills/humanforge/` into your agent's skills folder
(Claude Code: `.claude/skills/`, Codex/Cursor: your skills directory),
then ask for any UI. The skill forces the workflow: name a direction →
palette → type pairing → asymmetric layout → concrete copy → motion
with a reason → detector audit before shipping.

## CLI

```bash
python -m humanforge directions --tag fintech   # browse 42 directions
python -m humanforge recipe editorial           # full recipe for one
python -m humanforge palettes --mood dark       # CSS tokens, paste-ready
python -m humanforge fonts                      # 44 type pairings
python -m humanforge checklist                  # human-designer checklist
python -m humanforge audit index.html --json --min-score 70   # CI gate
```

### GitHub Action

```yaml
- uses: moinul-dev/humanforge@v0.1.0
  with:
    file: index.html
    min-score: "70"
```

## What the detector catches

Purple→blue gradients · gradient headline text · identical cards ·
uniform 3-column grids · everything-rounded · shadow-everywhere ·
glassmorphism spam · emoji-as-icons · Inter-only typography ·
everything-centred · AI copy clichés · unthemed Tailwind palette ·
pill-badge spam · the ✨ sparkle · uniform section padding ·
fake logo walls · missing design tokens.

Each finding ships with a concrete fix. Score ≥ 85 reads human-made;
below 50, a designer spots the AI in seconds.

## Showcase

**[humanforge.moinulstudio.xyz](https://humanforge.moinulstudio.xyz)** —
try the detector in your browser and browse the catalog.

## Why this exists

Built by [Moinul Islam](https://moinulstudio.xyz) in Noakhali,
Bangladesh — a solo maker who shipped 18+ live products on free tiers
and kept hearing his own complaint back: *"AI design always looks the
same; make it look human, like a top-5 world designer made it."*
HumanForge is that instruction, turned into a system.

## Contributing

New directions, palettes, pairings and detector rules are welcome —
see [CONTRIBUTING.md](CONTRIBUTING.md). Everything here is original;
please keep contributions original too.

## Licence

MIT — use it, fork it, ship human-looking things.
