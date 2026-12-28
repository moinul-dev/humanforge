"""AI-look detector: score HTML/CSS for generic AI-design tells.

Every rule is a *tell* — a pattern that appears far more often in
one-shot AI-generated pages than in work a human designer shipped.
No single tell proves anything; the score is the accumulation.
100 = reads human-made, 0 = textbook AI template.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

EMOJI = re.compile(
    "[\U0001F300-\U0001FAFF\u2600-\u27BF\uFE0F\u2728\u26A1\U0001F680\U0001F525]"
)

GENERIC_WORDS = [
    "elevate", "seamless", "seamlessly", "unlock", "supercharge",
    "revolutionize", "revolutionise", "cutting-edge", "game-changer",
    "game changer", "next-level", "next level", "empower", "leverage",
    "delve", "tapestry", "in today's fast-paced", "look no further",
    "whether you're a", "lorem ipsum", "boost your productivity",
    "take your", "to the next level", "all-in-one solution",
    "robust solution", "harness the power", "dive in", "get started today",
]

# Tailwind's default palette hexes — the fingerprint of unthemed output.
TAILWIND_DEFAULTS = {
    "#6366f1", "#8b5cf6", "#a855f7", "#3b82f6", "#06b6d4", "#ec4899",
    "#f43f5e", "#10b981", "#f59e0b", "#111827", "#1f2937", "#374151",
    "#6b7280", "#9ca3af", "#d1d5db", "#e5e7eb", "#f3f4f6", "#f9fafb",
    "#4f46e5", "#7c3aed", "#2563eb", "#0891b2", "#db2777",
}

PURPLE_BLUE = re.compile(
    r"(purple|violet|indigo|fuchsia).{0,40}(blue|cyan|sky)|"
    r"(blue|cyan|sky).{0,40}(purple|violet|indigo|fuchsia)|"
    r"#(6366f1|8b5cf6|a855f7|7c3aed|4f46e5).{0,40}#"
    r"(3b82f6|06b6d4|2563eb|0891b2|0ea5e9)|"
    r"#(3b82f6|06b6d4|2563eb|0891b2|0ea5e9).{0,40}#"
    r"(6366f1|8b5cf6|a855f7|7c3aed|4f46e5)",
    re.I | re.S,
)


@dataclass
class Finding:
    rule: str
    penalty: int
    detail: str
    fix: str


@dataclass
class Report:
    score: int
    grade: str
    findings: list = field(default_factory=list)

    def to_dict(self):
        return {
            "score": self.score,
            "grade": self.grade,
            "verdict": verdict(self.score),
            "findings": [vars(f) for f in self.findings],
        }


def verdict(score: int) -> str:
    if score >= 85:
        return "Reads human-made. Ship it."
    if score >= 70:
        return "Mostly human. A few tells to sand off."
    if score >= 50:
        return "Mixed. A designer would spot the AI in seconds."
    if score >= 30:
        return "Strong AI-template smell. Redesign the surface."
    return "Textbook AI template. Start from a direction, not a prompt."


def _count(pattern, text, flags=0):
    return len(re.findall(pattern, text, flags))


def audit(source: str) -> Report:
    # Script bodies are code, not design — a page *about* gradients
    # (or shipping this detector) must not flag itself.
    text = re.sub(r"<script\b[^>]*>.*?</script>", "", source, flags=re.I | re.S)
    low = text.lower()
    findings: list[Finding] = []

    def add(rule, penalty, detail, fix):
        findings.append(Finding(rule, penalty, detail, fix))

    # --- gradients -----------------------------------------------------
    gradients = _count(r"linear-gradient|radial-gradient|bg-gradient|gradient-to-", low)
    if gradients >= 6:
        add("gradient-overuse", 14, f"{gradients} gradients on one page",
            "Keep at most one gradient, or none. Flat colour + texture reads human.")
    elif gradients >= 3:
        add("gradient-overuse", 8, f"{gradients} gradients",
            "Cut to one deliberate gradient; make the rest flat.")
    elif gradients == 2:
        add("gradient-overuse", 4, "2 gradients",
            "One gradient is a choice; two is a habit. Pick one.")

    if PURPLE_BLUE.search(text):
        add("purple-blue-gradient", 14,
            "purple→blue gradient, the #1 AI-design fingerprint",
            "Choose a palette with a point of view (see `humanforge palettes`). "
            "If you must gradient, stay inside one hue family.")

    if _count(r"gradient-text|bg-clip-text|text-transparent", low) >= 2:
        add("gradient-headline-text", 8, "gradient-clipped headline text",
            "Set headlines in solid ink. Emphasis comes from size/weight/italic, not rainbow fill.")

    # --- identical cards / uniform grids -------------------------------
    classes = re.findall(r'class="([^"]+)"', text)
    from collections import Counter
    repeated = [(c, n) for c, n in Counter(classes).most_common()
                if n >= 5 and len(c) > 3 and "container" not in c]
    if repeated:
        c, n = repeated[0]
        add("identical-cards", min(14, 6 + n),
            f"same card markup repeated {n}× ('{c[:60]}…')",
            "Vary card sizes (bento), break one card out larger, or drop cards for a list/table.")
    if _count(r"grid-cols-3|repeat\(3,\s*1fr\)", low) >= 2:
        add("uniform-3col-grids", 8, "multiple identical 3-column grids",
            "Change rhythm per section: 2-col editorial, full-bleed, list, bento.")
    if _count(r"rounded-3xl|rounded-2xl|border-radius:\s*(1[6-9]|2\d|3\d)px", low) >= 8:
        add("everything-rounded", 7, "every surface has big uniform radius",
            "Mix radii: sharp images, small-radius buttons, one soft surface. Radius is a hierarchy.")
    if _count(r"shadow-(xl|2xl|lg)|box-shadow:[^;]*0\s+(1\d|2\d)px", low) >= 6:
        add("shadow-everywhere", 6, "large soft shadow on nearly everything",
            "Use borders and background contrast for depth; reserve shadow for one layer.")
    if _count(r"backdrop-blur|backdrop-filter|glass", low) >= 3:
        add("glassmorphism-overuse", 7, "frosted glass on multiple surfaces",
            "Glass works once. Elsewhere use solid surfaces with real contrast.")

    # --- emoji as icons --------------------------------------------------
    emojis = EMOJI.findall(text)
    if len(emojis) >= 6:
        add("emoji-icons", 12, f"{len(emojis)} emoji used as UI icons",
            "Replace with one icon set (Lucide/Phosphor) at one stroke weight, or typographic marks.")
    elif len(emojis) >= 3:
        add("emoji-icons", 7, f"{len(emojis)} emoji in the UI",
            "Emoji in headings/buttons is an AI tell. Use real icons or none.")

    # --- typography ------------------------------------------------------
    if re.search(r"font-family:\s*['\"]?inter|font-inter|'inter'", low) and not re.search(
        r"serif|display|grotesk|mono", low):
        add("default-inter-only", 8, "Inter everywhere, no display face",
            "Pair a characterful display face with a quiet text face (`humanforge fonts`).")
    if "font-family" not in low and "font-" not in low:
        add("no-typography", 8, "no font choices at all",
            "Type is 80% of the look. Choose a pairing before choosing colours.")
    if _count(r"text-center|text-align:\s*center", low) >= 8:
        add("everything-centred", 7, "nearly every block is centre-aligned",
            "Left-align body copy; centre only short hero lines. Asymmetry reads designed.")

    # --- copy tells --------------------------------------------------------
    hits = [w for w in GENERIC_WORDS if w in low]
    if len(hits) >= 4:
        add("generic-ai-copy", 14, f"AI copy clichés: {', '.join(hits[:6])}",
            "Write what the thing literally does, for whom, with one concrete number or noun.")
    elif len(hits) >= 2:
        add("generic-ai-copy", 8, f"AI copy clichés: {', '.join(hits[:4])}",
            "Swap clichés for specifics: a name, a number, a place, a verb only you would use.")
    elif len(hits) == 1:
        add("generic-ai-copy", 4, f"AI copy cliché: {hits[0]}",
            "Replace it with a concrete claim.")

    # --- default palette ---------------------------------------------------
    hexes = {h.lower() for h in re.findall(r"#[0-9a-fA-F]{6}\b", text)}
    defaults = hexes & TAILWIND_DEFAULTS
    if len(defaults) >= 5:
        add("tailwind-default-palette", 10,
            f"{len(defaults)} unthemed Tailwind default colours",
            "Define your own tokens (--ink, --paper, --accent) from a chosen palette.")
    elif len(defaults) >= 3:
        add("tailwind-default-palette", 5,
            f"{len(defaults)} Tailwind default colours",
            "Shift hues a few degrees and rename tokens; defaults are recognisable.")

    # --- pill badges & sparkle --------------------------------------------
    if _count(r"rounded-full[^\"']*text-(xs|sm)|pill|badge", low) >= 4:
        add("pill-badge-spam", 6, "pill badges sprinkled everywhere",
            "One badge per page, or use plain small-caps labels with rules/lines.")
    if "✨" in text or "sparkles" in low:
        add("sparkle-icon", 5, "✨ sparkle motif",
            "The sparkle is the universal 'AI made this' sticker. Remove it.")

    # --- structure tells -----------------------------------------------------
    if _count(r"<section", low) >= 4 and _count(r"py-(16|20|24|32)|padding:\s*(6|8|10)rem", low) >= 4:
        add("uniform-section-padding", 5, "every section has identical huge padding",
            "Vary section rhythm: tight list after a tall hero, one full-bleed break.")
    if re.search(r"trusted by|backed by", low) and _count(r"<img|logo", low) >= 3:
        add("fake-logo-wall", 5, "'Trusted by' logo wall",
            "Only show logos you have permission for; otherwise show numbers or quotes.")
    if not re.search(r"--[a-z-]+:", low) and len(hexes) >= 6:
        add("no-design-tokens", 5, "raw hex values, no CSS custom properties",
            "Tokenise colour/type/spacing; systems read human, scattered hex reads generated.")

    penalty = sum(f.penalty for f in findings)
    score = max(0, 100 - penalty)
    grade = ("A" if score >= 85 else "B" if score >= 70 else
             "C" if score >= 50 else "D" if score >= 30 else "F")
    findings.sort(key=lambda f: -f.penalty)
    return Report(score=score, grade=grade, findings=findings)
