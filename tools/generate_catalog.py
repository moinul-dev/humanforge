#!/usr/bin/env python3
"""Generate HumanForge catalogs (data/*.json + skill references).

All entries are original to this project. Run after editing the lists:
    python3 tools/generate_catalog.py
"""
import colorsys
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# name, tags, when, layout, type, motion, avoid
DIRECTIONS = [
 ("Editorial Broadsheet", "agency,portfolio,blog", "You have real words and want authority",
  "12-col newspaper grid, rules between stories, drop cap, folio numbers",
  "High-contrast serif display + grotesque labels, small caps kickers",
  "Almost none; underline sweeps and image scale on hover",
  "Cards, shadows, centred hero"),
 ("Swiss Poster", "agency,saas,event", "One message must land in 2 seconds",
  "Huge type bleeding off-edge, strict baseline grid, one red block",
  "Neo-grotesque, tight tracking, uppercase labels",
  "Type slides on load, nothing else moves",
  "Gradients, rounded corners, decorative blobs"),
 ("Warm Paper Studio", "agency,portfolio,local", "Small studio selling craft and care",
  "Off-white paper, asymmetric two-col, taped-photo overlaps, margin notes",
  "Soft serif + humanist sans, italic asides",
  "Gentle rise-in, hand-drawn underline draw",
  "Pure white, blue links, stock smiling teams"),
 ("Brutalist Concrete", "portfolio,dev-tool,music", "Audience respects rawness over polish",
  "Exposed grid lines, raw borders, monospace everything, table layouts",
  "Mono + condensed grotesque, all sizes from one scale",
  "Instant state changes, marquee tickers",
  "Soft shadows, pastel, friendly illustration"),
 ("Darkroom", "photography,film,portfolio", "Images are the product",
  "Near-black canvas, full-bleed frames, captions like contact sheets",
  "Small grotesque captions, huge thin display",
  "Slow crossfades, cursor becomes 'view'",
  "Colourful UI chrome competing with photos"),
 ("Bento Workshop", "saas,dev-tool,ai", "Many features, one screen, no scrolling story",
  "Uneven bento tiles, one tile live/demo, one tile a number",
  "Geometric sans, tabular numerals",
  "Tiles stagger in; live tile actually animates data",
  "Equal tiles, emoji per tile, gradient tiles"),
 ("Retro Terminal", "dev-tool,cli,open-source", "Developers are the buyers",
  "Window chrome, command lines as hero, output as proof",
  "Mono display, syntax colours as palette",
  "Typewriter lines, blinking cursor, copy-button feedback",
  "Marketing fluff above the fold"),
 ("Japanese Ma", "wellness,architecture,tea", "Calm is the selling point",
  "70% empty space, one object off-centre, vertical text accents",
  "Light serif, generous letter-spacing, tiny labels",
  "Slow fades only; nothing bounces",
  "Filling space because it feels empty"),
 ("Art Deco Hotel", "hospitality,luxury,event", "Glamour with geometry",
  "Symmetrical arches, sunburst lines, framed panels, gold rules",
  "Deco display + elegant serif text",
  "Lines draw themselves; doors open on scroll",
  "Neon, glassmorphism, casual copy"),
 ("Field Notes", "outdoor,education,science", "Curiosity and observation",
  "Graph-paper ground, sketches, annotations, specimen labels",
  "Handwritten accents + clean sans body",
  "Draw-on diagrams, pin drops on a map",
  "Corporate blue, generic icons"),
 ("Neo-Bank Ledger", "fintech,saas", "Money product that must feel precise",
  "Ledger rows, tabular numbers, sparklines inline, dense but calm",
  "Grotesque + mono numerals, tabular figures everywhere",
  "Numbers count once; rows highlight on hover",
  "Purple gradient, floating 3D coins"),
 ("Clinic Calm", "health,wellness", "Trust without coldness",
  "Soft blocks, big readable type, one reassuring photo, clear steps",
  "Rounded humanist sans, sentence case",
  "Slow breathing-scale on one element",
  "Stock doctor pointing at hologram"),
 ("Market Stall", "food,local,ecommerce", "Abundance and appetite",
  "Dense colourful grid, price tags as design, chalkboard headers",
  "Chunky display + handwritten prices",
  "Tags wiggle on hover; marquee of today's items",
  "Minimal white space worship"),
 ("Gallery White Cube", "art,luxury,portfolio", "Work speaks, frame whispers",
  "Vast white, one work per viewport, wall-label captions",
  "Tiny grotesque labels, no display font at all",
  "Scroll is the only motion",
  "Hero headline competing with the art"),
 ("Y2K Chrome", "music,fashion,gen-z", "Playful nostalgia, chrome and sticker energy",
  "Sticker overlaps, chrome blobs, starbursts, rotated labels",
  "Bubble display + techno mono",
  "Wobble, spin, cursor trails (tasteful, capped)",
  "Corporate restraint; also overdoing it into parody"),
 ("Nordic Cabin", "hospitality,product,wellness", "Warm minimalism, wood and wool",
  "Warm neutrals, big soft images, lots of air, left-aligned text",
  "Serif display, quiet sans, sentence case",
  "Slow image parallax, fade-ups",
  "Pure white + grey (that is office, not cabin)"),
 ("Data Newsroom", "media,saas,research", "Charts are the headline",
  "Chart-first hero, annotated axes, source lines, methodology box",
  "Serif headlines, sans chart labels, mono numbers",
  "Bars grow once when scrolled into view",
  "Decorative charts with fake data"),
 ("Fashion Editorial", "fashion,ecommerce,beauty", "Desire through restraint and scale",
  "Full-bleed imagery, type over image corners, index numbers",
  "Didone serif huge, tiny tracked-out labels",
  "Image reveals with clip-path, slow zooms",
  "Cards with shadows and star ratings everywhere"),
 ("Workshop Manual", "hardware,dev-tool,education", "Built things, explained honestly",
  "Exploded diagrams, numbered steps, spec tables, safety-yellow accents",
  "Condensed grotesque + mono specs",
  "Parts assemble on scroll",
  "Lifestyle photos hiding the product"),
 ("Seaside Postcard", "travel,hospitality,local", "Place is the product",
  "Postcard frames, stamp corners, handwritten captions, map strip",
  "Retro serif + handwriting accents",
  "Postcards fan out on hover",
  "Generic travel-gradient hero"),
 ("Midnight Jazz Club", "music,event,hospitality", "After-dark sophistication",
  "Deep green/black, brass rules, programme-style listings",
  "Elegant serif italic + spaced caps",
  "Spotlight glow follows pointer subtly",
  "Neon purple club clichés"),
 ("School Notebook", "education,kids,language", "Learning that feels friendly, not corporate",
  "Ruled lines, margin doodles, sticker rewards, big tap targets",
  "Rounded display, clear sans body",
  "Doodles draw in; correct answers pop",
  "Dashboard-grey admin look"),
 ("Legal Gravitas", "legal,finance,consulting", "Seriousness is the brand",
  "Centred crest-like lockup, narrow measure, numbered practice areas",
  "Classic serif, small caps, no sans display",
  "None. Stillness signals confidence",
  "Startup slang, bright accent buttons"),
 ("Streetwear Drop", "fashion,ecommerce,music", "Scarcity and heat",
  "Countdown, huge product, grid of drops, sold-out stamps",
  "Condensed black display, mono prices",
  "Ticker, glitch on hover (brief)",
  "Explaining too much; let the drop speak"),
 ("Botanical Apothecary", "beauty,wellness,food", "Natural, crafted, ingredient-led",
  "Cream ground, botanical line art, label-style panels, seals",
  "Old-style serif + letterpress labels",
  "Leaves sway almost imperceptibly",
  "Clinical white + teal wellness cliché"),
 ("Space Agency", "ai,dev-tool,science", "Technical ambition without sci-fi cheese",
  "Black, blueprint grids, telemetry rows, mission-patch badge",
  "Grotesque + mono telemetry, tracked caps",
  "Counters, orbit lines drawing, status blinks",
  "Purple nebula gradients and glow text"),
 ("Civic Service", "government,nonprofit,education", "Everyone must succeed, including on old phones",
  "Plain language, huge tap targets, step-by-step, print-friendly",
  "System sans, 18px+, high contrast",
  "None beyond focus states",
  "Carousels, modals, clever navigation"),
 ("Record Store", "music,ecommerce,media", "Browsing as pleasure",
  "Crate-digging grid, genre tabs as dividers, staff-pick stickers",
  "Grotesque + hand-written pick notes",
  "Sleeves slide out on hover",
  "Algorithmic 'for you' sameness"),
 ("Architecture Portfolio", "architecture,agency", "Space, light, restraint",
  "Plans and photos side by side, coordinates, project index table",
  "Light grotesque, tiny labels, big numerals",
  "Plan lines draw; photos fade",
  "Marketing adjectives; show drawings"),
 ("Toybox", "kids,game,education", "Joy first, parents second",
  "Chunky shapes, primary colours with one twist, big characters",
  "Rounded chunky display",
  "Squash-and-stretch buttons, confetti on success",
  "Muted corporate palette"),
 ("Noir Detective", "game,media,book", "Mystery and atmosphere",
  "Venetian-blind light stripes, case-file panels, typewriter notes",
  "Typewriter mono + condensed display",
  "Flashlight cursor reveal on one section",
  "Explaining the mystery in the hero"),
 ("Solarpunk Garden", "climate,nonprofit,food", "Hopeful futures, plants + tech",
  "Leaf greens, sun yellows, arch windows, community photos",
  "Warm serif + friendly sans",
  "Vines grow along section edges",
  "Dystopian dark mode, guilt copy"),
 ("Pixel Arcade", "game,dev-tool,event", "Retro play, modern performance",
  "Pixel borders, sprite icons, high-score tables",
  "Pixel display for headings only, readable sans body",
  "8-bit steps, blinking 'press start'",
  "Pixel body text nobody can read"),
 ("Atelier Tailor", "fashion,luxury,local", "Made-to-measure craft",
  "Measuring-tape rules, fabric swatches, appointment-first layout",
  "Refined serif, letterspaced labels",
  "Stitch line draws along seams",
  "Fast-fashion urgency tactics"),
 ("Observatory", "science,education,ai", "Wonder with rigour",
  "Star charts, coordinate grids, instrument-panel data",
  "Serif display + mono data",
  "Slow star drift, telescope pan on scroll",
  "Astrology purple and crystals"),
 ("Bakery Morning", "food,local,ecommerce", "Warmth you can smell",
  "Cream + crust browns, today's list, big crumb photography",
  "Soft serif display, handwritten specials",
  "Steam wisps (CSS, subtle), timer for next batch",
  "Cold minimal café template"),
 ("Law of the Sea", "travel,nonprofit,media", "Maritime heritage",
  "Nautical charts, rope rules, signal-flag accents, port index",
  "Engraved serif + mono coordinates",
  "Tide line moves with scroll progress",
  "Beach-stock-photo hero"),
 ("Glasshouse", "architecture,wellness,product", "Light through structure",
  "Pale green-white, thin frames, plants against grids",
  "Light grotesque, airy spacing",
  "Light shifts across panels over time",
  "Heavy dark sections"),
 ("Zine Riot", "music,media,nonprofit", "DIY energy, photocopied truth",
  "Cut-and-paste collage, ransom type sizes, tape and staples",
  "Mixed faces on purpose, marker annotations",
  "Jitter on hover, sticker slap-in",
  "Grid perfection; also unreadable chaos"),
 ("Precision Instrument", "hardware,health,dev-tool", "Engineering you can trust",
  "Dial/readout motifs, tolerance tables, calibration marks",
  "Grotesque + mono, tabular everything",
  "Needle settles; values tick to real numbers",
  "Lifestyle imagery over specs"),
 ("Desert Modern", "hospitality,architecture,product", "Heat, stone, shadow",
  "Sand and clay tones, arch shadows, huge sun disc motif",
  "Warm grotesque, wide tracking",
  "Shadow angles shift on scroll",
  "Tropical teal-and-pink"),
 ("Library Reading Room", "book,education,media", "Quiet depth, long reading",
  "Narrow measure, footnotes, chapter numerals, green-shade accent",
  "Book serif body 19px+, small caps headings",
  "Page-turn reveals between chapters",
  "Popups, autoplay, infinite feeds"),
]

# name, display, text, note
FONTS = [
 ("Broadsheet", "Playfair Display", "Source Sans 3", "Newspaper authority"),
 ("Swiss Army", "Archivo", "Archivo", "One family, weight does the work"),
 ("Warm Studio", "Fraunces", "Work Sans", "Soft serif, friendly sans"),
 ("Terminal", "Space Grotesk", "IBM Plex Mono", "Tech with a pulse"),
 ("Deco Hotel", "Cinzel", "Cormorant Garamond", "Glamour, use sparingly"),
 ("Field Notes", "Caveat", "Public Sans", "Handwriting accents only"),
 ("Ledger", "Inter Tight", "IBM Plex Mono", "Fintech precision (tabular nums)"),
 ("Clinic", "Nunito Sans", "Nunito Sans", "Rounded, reassuring"),
 ("Market", "Archivo Black", "Archivo", "Chunky prices and headlines"),
 ("Gallery", "Helvetica Now", "Helvetica Now", "Or Inter; invisibility as style"),
 ("Y2K", "Unbounded", "Space Mono", "Chrome-era bubble + techno"),
 ("Nordic", "Libre Caslon Text", "Inter", "Cabin warmth, office clarity"),
 ("Newsroom", "Newsreader", "Archivo", "Charts + serif headlines"),
 ("Fashion", "Bodoni Moda", "Archivo", "Didone drama, tiny labels"),
 ("Manual", "Oswald", "IBM Plex Mono", "Condensed instructions"),
 ("Postcard", "DM Serif Display", "Caveat", "Retro place branding"),
 ("Jazz Club", "Cormorant Garamond", "Jost", "Italic elegance + geometric caps"),
 ("Notebook", "Baloo 2", "Nunito", "Kids learning, big and kind"),
 ("Gravitas", "EB Garamond", "EB Garamond", "Law-firm stillness"),
 ("Drop", "Anton", "Space Mono", "Streetwear heat"),
 ("Apothecary", "IM Fell English", "Spectral", "Letterpress botanical"),
 ("Mission", "Archivo Expanded", "JetBrains Mono", "Telemetry and patches"),
 ("Civic", "Public Sans", "Public Sans", "Accessible by default"),
 ("Record Store", "Archivo", "Caveat", "Staff-pick handwriting"),
 ("Blueprint", "Archivo Light", "IBM Plex Mono", "Architecture labels"),
 ("Toybox", "Fredoka", "Nunito", "Chunky joy"),
 ("Noir", "Special Elite", "Oswald", "Typewriter case files"),
 ("Solarpunk", "Fraunces", "Public Sans", "Hopeful and warm"),
 ("Arcade", "Press Start 2P", "Inter", "Pixel headings ONLY"),
 ("Atelier", "Cormorant", "Jost", "Tailored refinement"),
 ("Observatory", "Spectral", "JetBrains Mono", "Wonder + data"),
 ("Bakery", "DM Serif Text", "Work Sans", "Morning warmth"),
 ("Maritime", "IM Fell English SC", "IBM Plex Mono", "Charts and coordinates"),
 ("Glasshouse", "Jost", "Jost", "Light geometric air"),
 ("Zine", "Archivo Black", "Special Elite", "Cut-and-paste clash"),
 ("Instrument", "Inter Tight", "JetBrains Mono", "Readouts and tolerances"),
 ("Desert", "Archivo", "Archivo", "Wide tracking, warm weights"),
 ("Reading Room", "Source Serif 4", "Source Sans 3", "Long-form comfort"),
 ("Bengali Editorial", "Noto Serif Bengali", "Hind Siliguri", "Bangla-first publishing"),
 ("Bengali Modern", "Baloo Da 2", "Hind Siliguri", "Friendly Bangla product UI"),
 ("Arabic Elegant", "Amiri", "IBM Plex Sans Arabic", "RTL editorial"),
 ("Devanagari Bold", "Tiro Devanagari Hindi", "Mukta", "Hindi editorial"),
 ("Mono Everything", "JetBrains Mono", "JetBrains Mono", "Brutalist dev honesty"),
 ("Variable Play", "Fraunces", "Space Grotesk", "Optical sizes + tech sans"),
]

FAMILIES = [
 ("Ink & Paper", 40, 0.35), ("Forest Floor", 130, 0.32), ("Clay Kiln", 18, 0.45),
 ("Deep Sea", 205, 0.45), ("Marigold", 42, 0.75), ("Oxblood", 350, 0.45),
 ("Slate Quarry", 215, 0.12), ("Moss Stone", 95, 0.28), ("Plum Dusk", 285, 0.30),
 ("Copper Wire", 25, 0.55), ("Teal Glass", 175, 0.40), ("Sand Dune", 36, 0.40),
 ("Midnight Ink", 230, 0.35), ("Rosewood", 335, 0.35), ("Olive Grove", 70, 0.32),
 ("Signal Red", 4, 0.70),
]
MOODS = [("Light", 0.96, 0.16), ("Warm", 0.92, 0.20), ("Dark", 0.10, 0.88), ("Bold", 0.55, 0.97)]


def hsl_hex(h, s, l):
    r, g, b = colorsys.hls_to_rgb((h % 360) / 360, l, s)
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))


def palettes():
    out = []
    for name, hue, sat in FAMILIES:
        for mood, bg_l, ink_l in MOODS:
            dark = mood in ("Dark", "Bold")
            out.append({
                "name": f"{name} {mood}",
                "paper": hsl_hex(hue, min(sat, 0.45), bg_l),
                "ink": hsl_hex(hue, min(sat + 0.1, 0.6), ink_l),
                "accent": hsl_hex(hue + 28, min(sat + 0.35, 0.85), 0.62 if dark else 0.42),
                "muted": hsl_hex(hue, sat * 0.5, 0.62 if dark else 0.45),
                "line": hsl_hex(hue, sat * 0.6, 0.28 if dark else 0.82),
                "mood": mood.lower(),
            })
    return out


def main():
    directions = [dict(zip(
        ["name", "tags", "when", "layout", "type", "motion", "avoid"], d))
        for d in DIRECTIONS]
    fonts = [dict(zip(["name", "display", "text", "note"], f)) for f in FONTS]
    pals = palettes()
    os.makedirs(f"{ROOT}/data", exist_ok=True)
    for fname, data in [("directions.json", directions),
                        ("palettes.json", pals), ("fonts.json", fonts)]:
        with open(f"{ROOT}/data/{fname}", "w") as fh:
            json.dump(data, fh, indent=1, ensure_ascii=False)
    print(f"directions={len(directions)} palettes={len(pals)} fonts={len(fonts)}")

    ref = f"{ROOT}/skills/humanforge/references"
    os.makedirs(ref, exist_ok=True)
    with open(f"{ref}/directions.md", "w") as fh:
        fh.write("# Design directions\n\nPick ONE. Commit. Mixing three directions "
                 "is how AI soup happens.\n\n")
        for d in directions:
            fh.write(f"## {d['name']}\n- **Tags:** {d['tags']}\n- **When:** {d['when']}\n"
                     f"- **Layout:** {d['layout']}\n- **Type:** {d['type']}\n"
                     f"- **Motion:** {d['motion']}\n- **Avoid:** {d['avoid']}\n\n")
    with open(f"{ref}/palettes.md", "w") as fh:
        fh.write("# Palettes\n\nTokens: `--paper --ink --accent --muted --line`. "
                 "One accent. If everything is accented, nothing is.\n\n"
                 "| Palette | Paper | Ink | Accent | Muted | Line |\n|---|---|---|---|---|---|\n")
        for p in pals:
            fh.write(f"| {p['name']} | {p['paper']} | {p['ink']} | {p['accent']} "
                     f"| {p['muted']} | {p['line']} |\n")
    with open(f"{ref}/fonts.md", "w") as fh:
        fh.write("# Font pairings\n\nDisplay face carries the personality; text face "
                 "carries the reading. Never set body copy in the display face.\n\n"
                 "| Pairing | Display | Text | Note |\n|---|---|---|---|\n")
        for f in fonts:
            fh.write(f"| {f['name']} | {f['display']} | {f['text']} | {f['note']} |\n")
    print("references written")


if __name__ == "__main__":
    main()
