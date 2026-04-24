#!/usr/bin/env python3
import json
import os
import random
import secrets
import time
import uuid


STYLE_TEMPLATES = [
    {
        "name": "archive workbench",
        "intent": "calm, information-heavy interface with artifact-like detail",
        "allow": {
            "analog",
            "archive",
            "data",
            "dense",
            "editorial",
            "neutral",
            "operational",
            "paper",
            "precise",
            "quiet",
            "warm",
        },
        "avoid": {"playful", "neon", "luxury", "soft_app", "cinematic"},
    },
    {
        "name": "field instrument",
        "intent": "rugged but polished tool surface for monitoring and control",
        "allow": {
            "analog",
            "cool",
            "data",
            "dense",
            "hardware",
            "industrial",
            "operational",
            "precise",
            "signal",
            "tactile",
        },
        "avoid": {"pastel", "luxury", "decorative", "editorial"},
    },
    {
        "name": "civic console",
        "intent": "public-service clarity with accessible hierarchy and restrained color",
        "allow": {
            "civic",
            "clear",
            "data",
            "neutral",
            "operational",
            "precise",
            "quiet",
            "spacious",
            "trust",
            "warm",
        },
        "avoid": {"neon", "luxury", "cinematic", "playful"},
    },
    {
        "name": "editorial product",
        "intent": "content-forward digital product with strong composition",
        "allow": {
            "clear",
            "editorial",
            "expressive",
            "neutral",
            "paper",
            "premium",
            "quiet",
            "spacious",
            "warm",
        },
        "avoid": {"hardware", "neon", "dense", "industrial"},
    },
    {
        "name": "studio system",
        "intent": "creative production surface with disciplined expressiveness",
        "allow": {
            "clear",
            "creative",
            "expressive",
            "modular",
            "neutral",
            "precise",
            "premium",
            "spacious",
            "tactile",
        },
        "avoid": {"civic", "archive", "cute", "neon"},
    },
    {
        "name": "lab notebook",
        "intent": "research environment with measured experimentation",
        "allow": {
            "analog",
            "cool",
            "data",
            "modular",
            "neutral",
            "paper",
            "precise",
            "quiet",
            "science",
            "spacious",
        },
        "avoid": {"luxury", "cinematic", "playful", "warm"},
    },
    {
        "name": "market terminal",
        "intent": "fast scanning, comparison, and state changes without visual noise",
        "allow": {
            "clear",
            "cool",
            "data",
            "dense",
            "modular",
            "operational",
            "precise",
            "signal",
            "trust",
        },
        "avoid": {"decorative", "pastel", "paper", "spacious"},
    },
    {
        "name": "atelier ledger",
        "intent": "hand-touched commerce or portfolio system with durable structure",
        "allow": {
            "analog",
            "craft",
            "editorial",
            "neutral",
            "paper",
            "premium",
            "quiet",
            "tactile",
            "warm",
        },
        "avoid": {"neon", "hardware", "industrial", "data"},
    },
    {
        "name": "navigation deck",
        "intent": "spatial, route-aware interface with strong orientation cues",
        "allow": {
            "analog",
            "clear",
            "cool",
            "data",
            "map",
            "modular",
            "operational",
            "precise",
            "signal",
        },
        "avoid": {"luxury", "cute", "paper", "decorative"},
    },
    {
        "name": "quiet retail",
        "intent": "browse-and-compare experience with warmth but no decorative excess",
        "allow": {
            "clear",
            "consumer",
            "neutral",
            "premium",
            "quiet",
            "spacious",
            "tactile",
            "trust",
            "warm",
        },
        "avoid": {"industrial", "hardware", "neon", "dense"},
    },
    {
        "name": "maker dashboard",
        "intent": "hands-on builder UI with visible system feedback",
        "allow": {
            "creative",
            "data",
            "dense",
            "hardware",
            "modular",
            "operational",
            "precise",
            "signal",
            "tactile",
        },
        "avoid": {"luxury", "paper", "civic", "cinematic"},
    },
    {
        "name": "museum index",
        "intent": "collection browsing with provenance, rhythm, and quiet authority",
        "allow": {
            "archive",
            "editorial",
            "neutral",
            "paper",
            "premium",
            "quiet",
            "spacious",
            "trust",
            "warm",
        },
        "avoid": {"neon", "hardware", "playful", "industrial"},
    },
]

PALETTE_BASES = [
    {"text": "limestone, graphite, bone, and a single vermilion action accent", "tags": {"warm", "paper", "neutral", "signal"}},
    {"text": "mist gray, black ink, weathered teal, and dull brass markers", "tags": {"cool", "archive", "analog", "premium"}},
    {"text": "porcelain white, slate, eucalyptus, and soft amber state colors", "tags": {"civic", "trust", "quiet", "warm"}},
    {"text": "charcoal, zinc, optic white, and safety green used only for success", "tags": {"hardware", "industrial", "signal", "operational"}},
    {"text": "warm grayscale, smoked olive, and restrained coral highlights", "tags": {"warm", "neutral", "consumer", "quiet"}},
    {"text": "blue-gray concrete, off-white panels, and marine navigation orange", "tags": {"cool", "map", "signal", "operational"}},
    {"text": "recycled paper, dark umber text, muted clay, and cobalt annotations", "tags": {"paper", "craft", "editorial", "warm"}},
    {"text": "soft black, frost, pale cyan, and small sulfur status accents", "tags": {"cool", "data", "signal", "precise"}},
    {"text": "chalk white, carbon, sage, and oxblood emphasis", "tags": {"premium", "editorial", "neutral", "quiet"}},
    {"text": "sandstone, ink, faded denim, and careful marigold affordances", "tags": {"warm", "civic", "paper", "trust"}},
    {"text": "graphite, steel blue, ceramic white, and low-saturation mint feedback", "tags": {"cool", "data", "trust", "clear"}},
    {"text": "blackened green, fog, pewter, and one pale lime diagnostic accent", "tags": {"hardware", "data", "signal", "cool"}},
    {"text": "milk glass, aubergine ink, desaturated rose, and polished nickel", "tags": {"premium", "editorial", "consumer", "quiet"}},
    {"text": "canvas, deep navy text, tobacco linework, and small carmine warnings", "tags": {"archive", "analog", "paper", "warm"}},
    {"text": "white enamel, cool gray, cobalt utility blue, and restrained tangerine alerts", "tags": {"clear", "civic", "operational", "trust"}},
    {"text": "ash, basalt, reed green, and muted signal yellow for pending states", "tags": {"industrial", "neutral", "signal", "operational"}},
]

ACCENT_BEHAVIOR = [
    {"text": "bright color is capped at 8% of the screen and reserved for action or state", "tags": {"clear", "operational", "quiet", "trust"}},
    {"text": "accent appears as thin rules, small badges, and selected controls rather than large fills", "tags": {"precise", "editorial", "archive", "premium"}},
    {"text": "warnings and destructive actions use separate hues from the primary action color", "tags": {"civic", "data", "trust", "operational"}},
    {"text": "use colored surfaces only for transient states, never as decorative background fields", "tags": {"clear", "data", "quiet", "operational"}},
    {"text": "one vivid diagnostic color can spike against otherwise muted surfaces", "tags": {"hardware", "signal", "data", "industrial"}},
    {"text": "accent color should feel like ink, tape, enamel, or signal paint, not a glow", "tags": {"analog", "craft", "hardware", "paper"}},
]

TYPOGRAPHY = [
    {"text": "compact grotesk for UI, tabular numerals, and a measured serif for rare emphasis", "tags": {"archive", "data", "dense", "editorial"}},
    {"text": "humanist sans with generous apertures, medium-weight headings, and quiet labels", "tags": {"civic", "clear", "trust", "spacious"}},
    {"text": "technical mono for metadata only, paired with a neutral sans for reading", "tags": {"data", "hardware", "operational", "precise"}},
    {"text": "editorial serif headlines with utilitarian sans controls and short line lengths", "tags": {"editorial", "paper", "premium", "spacious"}},
    {"text": "condensed headings for navigation density balanced by relaxed body copy", "tags": {"dense", "operational", "clear", "modular"}},
    {"text": "plain system stack with deliberate scale, tabular figures, and no decorative display face", "tags": {"clear", "civic", "operational", "trust"}},
    {"text": "warm sans with sturdy lowercase forms and small caps for section markers", "tags": {"craft", "consumer", "warm", "tactile"}},
    {"text": "crisp neo-grotesk with narrow labels and high-legibility numeric readouts", "tags": {"cool", "data", "market", "precise"}},
    {"text": "bookish serif accents, sans body copy, and metadata treated like catalog labels", "tags": {"archive", "museum", "editorial", "paper"}},
    {"text": "geometric sans used sparingly, softened by larger line height and restrained weights", "tags": {"creative", "premium", "spacious", "clear"}},
    {"text": "industrial sans with squared punctuation, but friendly body rhythm", "tags": {"hardware", "industrial", "tactile", "operational"}},
    {"text": "high x-height sans, compact captions, and display type only for true page titles", "tags": {"consumer", "clear", "quiet", "trust"}},
]

LAYOUTS = [
    {"text": "asymmetric 12-column grid with a persistent context rail and dense content lanes", "tags": {"dense", "data", "operational", "modular"}},
    {"text": "full-width bands, thin section dividers, and compact interactive islands", "tags": {"civic", "clear", "spacious", "trust"}},
    {"text": "editorial stack with oversized first object and precise supporting controls", "tags": {"editorial", "premium", "spacious", "paper"}},
    {"text": "split workbench: primary canvas, right-side inspector, and bottom status strip", "tags": {"creative", "hardware", "operational", "tactile"}},
    {"text": "ledger-like rows, sticky filters, and measured gutters instead of floating cards", "tags": {"archive", "data", "paper", "dense"}},
    {"text": "map-deck layout with overview pane, route list, and anchored detail drawer", "tags": {"map", "data", "operational", "precise"}},
    {"text": "modular panel grid with hairline dividers and strong alignment anchors", "tags": {"modular", "data", "precise", "clear"}},
    {"text": "catalog layout with image-led rhythm, compact facets, and provenance side notes", "tags": {"museum", "archive", "premium", "editorial"}},
    {"text": "single-page tool layout with sticky command bar and progressive detail panes", "tags": {"operational", "clear", "tactile", "dense"}},
    {"text": "mobile-first stacked controls that expand into instrument panels on desktop", "tags": {"clear", "consumer", "operational", "spacious"}},
    {"text": "dashboard grid with calm gutters, fixed-height status cells, and no nested cards", "tags": {"data", "dense", "market", "precise"}},
    {"text": "portfolio-browser layout with quiet whitespace, sharp captions, and grounded navigation", "tags": {"creative", "editorial", "premium", "spacious"}},
]

SURFACES = [
    {"text": "matte panels with 1px borders, shallow shadows only for active overlays", "tags": {"clear", "operational", "quiet", "trust"}},
    {"text": "paper-like surfaces with visible dividers, stamp-like labels, and no faux texture", "tags": {"archive", "paper", "analog", "editorial"}},
    {"text": "enamel or powder-coated hardware feel with beveled focus states kept subtle", "tags": {"hardware", "industrial", "tactile", "signal"}},
    {"text": "flat editorial surfaces with typographic contrast carrying most hierarchy", "tags": {"editorial", "premium", "spacious", "quiet"}},
    {"text": "dense table surfaces with alternating row tint under 4% contrast delta", "tags": {"data", "dense", "market", "operational"}},
    {"text": "modular sheets with clipped corners on only one recurring component type", "tags": {"creative", "modular", "precise", "tactile"}},
    {"text": "public-service panels with high contrast, clear grouping, and broad tap targets", "tags": {"civic", "clear", "trust", "spacious"}},
    {"text": "catalog plinths: white space, low borders, and metadata placed outside image areas", "tags": {"museum", "premium", "archive", "quiet"}},
]

MOTIFS = [
    {"text": "registration marks and crop ticks", "tags": {"archive", "analog", "editorial", "precise"}},
    {"text": "topographic contour lines used as low-contrast separators", "tags": {"map", "analog", "quiet", "operational"}},
    {"text": "receipt tape rhythm and ledger row numbering", "tags": {"archive", "paper", "data", "dense"}},
    {"text": "calibration ticks, rulers, and small coordinate labels", "tags": {"hardware", "map", "science", "precise"}},
    {"text": "museum accession numbers and placard-like captions", "tags": {"museum", "archive", "editorial", "trust"}},
    {"text": "route fragments, waypoint dots, and compass-like orientation marks", "tags": {"map", "operational", "signal", "data"}},
    {"text": "status LEDs translated into flat dots and inline labels", "tags": {"hardware", "data", "signal", "operational"}},
    {"text": "stitched or taped separators rendered as simple CSS borders", "tags": {"craft", "analog", "tactile", "warm"}},
    {"text": "lab sample IDs, specimen bands, and tiny measurement scales", "tags": {"science", "data", "archive", "precise"}},
    {"text": "thumbnail contact sheets with strong captions and batch markers", "tags": {"creative", "editorial", "modular", "premium"}},
    {"text": "fold indicators and page tabs without skeuomorphic paper shadows", "tags": {"paper", "archive", "tactile", "quiet"}},
    {"text": "warning chevrons used only in blocked or destructive states", "tags": {"industrial", "hardware", "signal", "operational"}},
    {"text": "subtle chart baselines and reference bands behind quantitative content", "tags": {"data", "market", "clear", "precise"}},
    {"text": "small maker marks, edition tags, and object provenance chips", "tags": {"craft", "premium", "consumer", "archive"}},
]

INTERACTIONS = [
    {"text": "snappy focus rings with visible offset and no color-only state changes", "tags": {"clear", "civic", "trust", "operational"}},
    {"text": "pressed states feel tactile through border and transform changes under 1px", "tags": {"hardware", "tactile", "operational", "craft"}},
    {"text": "hover states change border weight or background tint before changing hue", "tags": {"quiet", "precise", "premium", "clear"}},
    {"text": "progressive reveal uses height and opacity under 180ms with reduced-motion fallback", "tags": {"clear", "consumer", "spacious", "trust"}},
    {"text": "state language is explicit: idle, selected, pending, warning, blocked, complete", "tags": {"data", "operational", "civic", "market"}},
    {"text": "segmented controls have a visible active plate and persistent labels", "tags": {"data", "hardware", "clear", "operational"}},
    {"text": "filters and facets update in place with quiet count changes, not celebratory motion", "tags": {"consumer", "archive", "market", "quiet"}},
    {"text": "drag or scrub interactions show coordinate feedback near the pointer", "tags": {"creative", "map", "hardware", "precise"}},
    {"text": "empty states offer the next operational step, not illustration-led encouragement", "tags": {"operational", "civic", "data", "clear"}},
    {"text": "selection states use shape, icon, and label changes in addition to accent color", "tags": {"trust", "clear", "accessibility", "consumer"}},
]

COMPOSITION_RULES = [
    {"text": "prefer borders and spacing over heavy shadows", "tags": {"quiet", "clear", "paper", "operational"}},
    {"text": "keep radius modest: 2px to 8px, with one sharper signature component", "tags": {"precise", "hardware", "editorial", "modular"}},
    {"text": "avoid centered hero symmetry unless the domain specifically needs ceremony", "tags": {"editorial", "creative", "operational", "archive"}},
    {"text": "make controls compact but keep hit targets accessible", "tags": {"dense", "data", "market", "operational"}},
    {"text": "align decorative motifs to real grid lines or data boundaries", "tags": {"precise", "map", "data", "archive"}},
    {"text": "let the primary object or workflow appear in the first viewport", "tags": {"consumer", "creative", "premium", "clear"}},
    {"text": "use whitespace as grouping, not as a replacement for hierarchy", "tags": {"spacious", "editorial", "premium", "trust"}},
    {"text": "cap simultaneous accent hues at two plus neutral state colors", "tags": {"clear", "signal", "trust", "quiet"}},
    {"text": "do not put cards inside cards; use bands, panels, or rows instead", "tags": {"modular", "operational", "data", "clear"}},
    {"text": "reserve illustration for content or state, not generic decoration", "tags": {"civic", "consumer", "trust", "premium"}},
    {"text": "make tables and lists feel intentionally designed, not default browser output", "tags": {"data", "dense", "archive", "market"}},
    {"text": "give one recurring element an unexpected silhouette without spreading it everywhere", "tags": {"creative", "tactile", "premium", "editorial"}},
]

CONSTRAINTS = [
    {"text": "avoid glassmorphism and blurred translucent panels", "tags": {"clear", "trust", "operational", "premium"}},
    {"text": "avoid purple-blue gradient dominance", "tags": {"clear", "quiet", "consumer", "civic"}},
    {"text": "avoid bright color covering large surfaces", "tags": {"signal", "data", "trust", "premium"}},
    {"text": "avoid rounded pill overload", "tags": {"precise", "hardware", "editorial", "operational"}},
    {"text": "avoid decorative whitespace that reduces workflow density", "tags": {"dense", "data", "operational", "market"}},
    {"text": "avoid faux skeuomorphic textures; imply material through rhythm and edges", "tags": {"analog", "paper", "hardware", "craft"}},
    {"text": "avoid cute empty states unless the user explicitly asks for playful tone", "tags": {"civic", "operational", "trust", "archive"}},
    {"text": "avoid tiny low-contrast metadata", "tags": {"archive", "museum", "data", "accessibility"}},
    {"text": "avoid hover-only affordances for important actions", "tags": {"consumer", "civic", "trust", "accessibility"}},
    {"text": "avoid oversized marketing hero type inside tool surfaces", "tags": {"operational", "data", "dense", "clear"}},
    {"text": "avoid one-note beige, slate, or purple palettes", "tags": {"quiet", "premium", "clear", "consumer"}},
    {"text": "avoid motion that changes layout while the user is scanning data", "tags": {"data", "market", "operational", "trust"}},
]


def normalize_tags(values):
    return set(values or [])


def compatible_items(items, allow, avoid):
    allow = normalize_tags(allow)
    avoid = normalize_tags(avoid)
    matches = []
    for item in items:
        tags = normalize_tags(item["tags"])
        if tags & avoid:
            continue
        if tags & allow:
            matches.append(item)
    return matches or [item for item in items if not (normalize_tags(item["tags"]) & avoid)] or items


def weighted_pick(rng, items, allow):
    allow = normalize_tags(allow)
    weights = []
    for item in items:
        tag_overlap = len(normalize_tags(item["tags"]) & allow)
        weights.append(1 + tag_overlap * tag_overlap)
    return rng.choices(items, weights=weights, k=1)[0]


def pick_compatible(rng, items, allow, avoid):
    return weighted_pick(rng, compatible_items(items, allow, avoid), allow)


def pick_many_compatible(rng, items, allow, avoid, count):
    pool = compatible_items(items, allow, avoid)
    if len(pool) <= count:
        rng.shuffle(pool)
        return pool

    picked = []
    available = pool[:]
    while len(picked) < count:
        item = pick_compatible(rng, available, allow, avoid)
        picked.append(item)
        available.remove(item)
    return picked


def text(item):
    return item["text"]


def main():
    seed = f"{int(time.time() * 1000)}-{os.getpid()}-{uuid.uuid4()}-{secrets.token_hex(12)}"
    rng = random.Random(seed)
    template = rng.choice(STYLE_TEMPLATES)
    allow = set(template["allow"])
    avoid = set(template["avoid"])

    palette = pick_compatible(rng, PALETTE_BASES, allow, avoid)
    palette_tags = normalize_tags(palette["tags"])
    combined_allow = allow | palette_tags

    accent = pick_compatible(rng, ACCENT_BEHAVIOR, combined_allow, avoid)
    typography = pick_compatible(rng, TYPOGRAPHY, combined_allow, avoid)
    layout = pick_compatible(rng, LAYOUTS, combined_allow, avoid)
    surface = pick_compatible(rng, SURFACES, combined_allow, avoid)
    motif = pick_compatible(rng, MOTIFS, combined_allow, avoid)
    interaction = pick_compatible(rng, INTERACTIONS, combined_allow, avoid)
    composition_rules = pick_many_compatible(rng, COMPOSITION_RULES, combined_allow, avoid, 3)
    constraints = pick_many_compatible(rng, CONSTRAINTS, combined_allow, avoid, 3)

    context = {
        "seed": seed,
        "style_template": template["name"],
        "template_intent": template["intent"],
        "compatibility_tags": sorted(combined_allow),
        "avoid_tags": sorted(avoid),
        "palette_prompt": f"{text(palette)}; {text(accent)}",
        "typography_prompt": text(typography),
        "layout_prompt": text(layout),
        "surface_prompt": text(surface),
        "motif_prompt": text(motif),
        "interaction_prompt": text(interaction),
        "composition_rules": [text(rule) for rule in composition_rules],
        "constraints": [text(constraint) for constraint in constraints],
        "variation_index": rng.randint(1000, 9999),
    }
    print(json.dumps(context, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
