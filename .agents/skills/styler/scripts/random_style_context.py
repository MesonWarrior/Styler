#!/usr/bin/env python3
import json
import math
import os
import random
import secrets
import time
import uuid
from collections import Counter


STYLE_TEMPLATES = [
    {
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
    {
        "intent": "high-trust scheduling or triage surface with calm urgency",
        "allow": {
            "accessibility",
            "civic",
            "clear",
            "cool",
            "data",
            "operational",
            "precise",
            "science",
            "trust",
        },
        "avoid": {"playful", "luxury", "decorative", "neon"},
    },
    {
        "intent": "logistics and inventory visibility with route-aware operational structure",
        "allow": {
            "archive",
            "data",
            "dense",
            "industrial",
            "map",
            "modular",
            "operational",
            "precise",
            "signal",
        },
        "avoid": {"luxury", "cute", "cinematic", "pastel"},
    },
    {
        "intent": "analytical workspace for comparing evidence, uncertainty, and signals",
        "allow": {
            "cool",
            "data",
            "modular",
            "neutral",
            "precise",
            "quiet",
            "science",
            "spacious",
            "trust",
        },
        "avoid": {"playful", "luxury", "warm", "decorative"},
    },
    {
        "intent": "live coordination interface where status, ownership, and next action stay visible",
        "allow": {
            "civic",
            "clear",
            "data",
            "dense",
            "operational",
            "precise",
            "signal",
            "trust",
        },
        "avoid": {"pastel", "paper", "luxury", "cinematic"},
    },
    {
        "intent": "premium browsing and comparison with provenance and buyer confidence",
        "allow": {
            "archive",
            "consumer",
            "editorial",
            "museum",
            "premium",
            "quiet",
            "spacious",
            "trust",
            "warm",
        },
        "avoid": {"industrial", "hardware", "neon", "dense"},
    },
    {
        "intent": "hands-on product customization with tactile controls and precise feedback",
        "allow": {
            "consumer",
            "craft",
            "creative",
            "hardware",
            "modular",
            "precise",
            "premium",
            "tactile",
            "warm",
        },
        "avoid": {"civic", "cinematic", "neon", "soft_app"},
    },
    {
        "intent": "long-form civic content with navigation, comparison, and plain-language trust",
        "allow": {
            "accessibility",
            "civic",
            "clear",
            "editorial",
            "paper",
            "quiet",
            "spacious",
            "trust",
        },
        "avoid": {"neon", "industrial", "playful", "luxury"},
    },
    {
        "intent": "live editorial system that balances breaking updates with durable context",
        "allow": {
            "clear",
            "data",
            "dense",
            "editorial",
            "modular",
            "operational",
            "precise",
            "signal",
            "trust",
        },
        "avoid": {"cute", "luxury", "decorative", "pastel"},
    },
    {
        "intent": "creative work presentation that still behaves like a serious tool",
        "allow": {
            "clear",
            "creative",
            "editorial",
            "modular",
            "precise",
            "premium",
            "quiet",
            "spacious",
        },
        "avoid": {"industrial", "civic", "dense", "neon"},
    },
    {
        "intent": "learning surface with progress, references, and supportive structure",
        "allow": {
            "accessibility",
            "civic",
            "clear",
            "consumer",
            "data",
            "paper",
            "spacious",
            "trust",
            "warm",
        },
        "avoid": {"luxury", "neon", "cinematic", "industrial"},
    },
    {
        "intent": "field service workflow with durable records and unmistakable status",
        "allow": {
            "analog",
            "archive",
            "data",
            "hardware",
            "industrial",
            "operational",
            "precise",
            "signal",
            "tactile",
        },
        "avoid": {"luxury", "playful", "pastel", "editorial"},
    },
    {
        "intent": "object browsing with location, relationship, and orientation as first-class cues",
        "allow": {
            "archive",
            "clear",
            "data",
            "map",
            "museum",
            "premium",
            "precise",
            "quiet",
            "spacious",
        },
        "avoid": {"neon", "cute", "industrial", "decorative"},
    },
    {
        "intent": "dark archival instrument panel with museum rigor and live system pressure",
        "allow": {
            "archive",
            "dark",
            "data",
            "dense",
            "hardware",
            "museum",
            "operational",
            "precise",
            "signal",
            "tactile",
        },
        "avoid": {"paper", "pastel", "soft_app", "cute", "decorative"},
    },
    {
        "intent": "bold control-room interface where chromatic status and dense structure carry the identity",
        "allow": {
            "chromatic",
            "cool",
            "dark",
            "data",
            "dense",
            "hardware",
            "industrial",
            "operational",
            "precise",
            "signal",
        },
        "avoid": {"paper", "pastel", "luxury", "warm", "soft_app"},
    },
    {
        "intent": "high-contrast editorial tool with severe typography and one assertive color system",
        "allow": {
            "chromatic",
            "creative",
            "dark",
            "editorial",
            "expressive",
            "modular",
            "precise",
            "premium",
            "signal",
        },
        "avoid": {"civic", "paper", "pastel", "cute", "soft_app"},
    },
]

PALETTE_BASES = [
    {
        "text": "green-black instrument glass, porcelain readouts, aged brass rules, active lime, and signal cyan",
        "tags": {"archive", "dark", "data", "hardware", "museum", "signal", "precise"},
        "rule": "archive_console_dark",
    },
    {
        "text": "black enamel, optic white, acid chartreuse controls, petroleum blue panels, and clipped red faults",
        "tags": {"chromatic", "dark", "hardware", "industrial", "operational", "signal"},
        "rule": "dark_signal",
    },
    {
        "text": "ink black, silver labels, cobalt rails, volt green state, and fuchsia exception marks",
        "tags": {"chromatic", "dark", "data", "creative", "precise", "signal"},
        "rule": "dark_chromatic",
    },
    {
        "text": "deep bottle green, ice text, brass dividers, cyan telemetry, and lime confirmation",
        "tags": {"archive", "cool", "dark", "data", "hardware", "signal"},
        "rule": "archive_console_dark",
    },
    {
        "text": "oxide black, cold white, hazard yellow, oxidized copper, and electric blue utility marks",
        "tags": {"chromatic", "dark", "industrial", "hardware", "operational", "signal"},
        "rule": "industrial_dark_chroma",
    },
    {
        "text": "white field, black ink, saturated cobalt structure, hot vermilion decisions, and mint confirmation",
        "tags": {"chromatic", "clear", "creative", "editorial", "signal", "precise"},
        "rule": "editorial_high_chroma",
    },
    {
        "text": "limestone, graphite, bone, and a generated vivid action accent",
        "tags": {"warm", "paper", "neutral", "signal"},
        "rule": "monochrome_vivid_accent",
    },
    {"text": "mist gray, black ink, weathered teal, and dull brass markers", "tags": {"cool", "archive", "analog", "premium"}},
    {
        "text": "porcelain white, slate, milk-glass control surfaces, a generated calm civic color, and soft warm state color",
        "tags": {"civic", "trust", "quiet", "warm"},
        "rule": "civic_trust",
    },
    {"text": "charcoal, zinc, optic white, and safety green used only for success", "tags": {"hardware", "industrial", "signal", "operational"}},
    {
        "text": "warm grayscale and generated restrained warm consumer highlights",
        "tags": {"warm", "neutral", "consumer", "quiet"},
        "rule": "warm_neutral_accent",
    },
    {
        "text": "blue-gray concrete, off-white panels, a narrow route gradient, and generated navigation signal color",
        "tags": {"cool", "map", "signal", "operational"},
        "rule": "cool_operational_signal",
    },
    {
        "text": "recycled paper, dark umber text, muted clay, and generated annotation ink",
        "tags": {"paper", "craft", "editorial", "warm"},
        "rule": "warm_paper_accent",
    },
    {
        "text": "soft black, frost, generated telemetry tint, and small high-energy status accent",
        "tags": {"cool", "data", "signal", "precise"},
        "rule": "data_telemetry",
    },
    {"text": "chalk white, carbon, sage, oxblood emphasis, and a low-sheen paper grain", "tags": {"premium", "editorial", "neutral", "quiet"}},
    {
        "text": "sandstone, ink, faded denim, and generated warm affordance color",
        "tags": {"warm", "civic", "paper", "trust"},
        "rule": "warm_paper_accent",
    },
    {"text": "graphite, steel blue, ceramic white, and low-saturation mint feedback", "tags": {"cool", "data", "trust", "clear"}},
    {"text": "blackened green, fog, pewter, and one pale lime diagnostic accent", "tags": {"hardware", "data", "signal", "cool"}},
    {"text": "milk glass, aubergine ink, desaturated rose, polished nickel, and soft reflection lines", "tags": {"premium", "editorial", "consumer", "quiet"}},
    {
        "text": "canvas, deep navy text, tobacco linework, and generated archival warning ink",
        "tags": {"archive", "analog", "paper", "warm"},
        "rule": "archive_annotation",
    },
    {
        "text": "white enamel, cool gray, generated utility blue, and generated restrained alert color",
        "tags": {"clear", "civic", "operational", "trust"},
        "rule": "civic_trust",
    },
    {
        "text": "ash, basalt, generated muted work color, and generated industrial signal",
        "tags": {"industrial", "neutral", "signal", "operational"},
        "rule": "industrial_warning",
    },
    {
        "text": "warm white, soot, faded bottle green, and generated precise intervention color",
        "tags": {"archive", "paper", "warm", "signal"},
        "rule": "archive_annotation",
    },
    {
        "text": "surgical white, ion gray, generated scrub color, and generated escalation mark",
        "tags": {"science", "civic", "cool", "trust"},
        "rule": "science_clean",
    },
    {
        "text": "railway cream, charcoal, generated transit color, and generated reflective cue",
        "tags": {"map", "civic", "clear", "signal"},
        "rule": "cool_operational_signal",
    },
    {
        "text": "deep indigo, chalk, generated telemetry tint, and generated live accent",
        "tags": {"data", "cool", "signal", "operational"},
        "rule": "data_telemetry",
    },
    {
        "text": "raw canvas, walnut ink, generated natural hue, and generated clay emphasis",
        "tags": {"craft", "analog", "warm", "premium"},
        "rule": "craft_earth",
    },
    {
        "text": "porcelain, graphite, generated archival undertone, and careful generated jewel annotation",
        "tags": {"museum", "archive", "premium", "quiet"},
        "rule": "museum_jewel",
    },
    {
        "text": "storm gray, ice, generated petroleum hue, and generated corrosion signal",
        "tags": {"industrial", "hardware", "cool", "signal"},
        "rule": "industrial_warning",
    },
    {"text": "eggshell, carbon black, faded lilac, and oxidized copper detail marks", "tags": {"editorial", "premium", "quiet", "warm"}},
    {"text": "fog white, asphalt, public-library green, and cautious cinnabar alerts", "tags": {"civic", "trust", "clear", "paper"}},
    {"text": "soft graphite, vellum, dusk blue, and low-volume apricot affordances", "tags": {"editorial", "paper", "spacious", "quiet"}},
    {
        "text": "black glass, pearl gray, generated dim data tint, and generated fault marker",
        "tags": {"data", "cool", "precise", "signal"},
        "rule": "data_telemetry",
    },
    {"text": "oat paper, ink blue, olive drab, and stamped red approval marks", "tags": {"archive", "analog", "paper", "operational"}},
    {
        "text": "clean clay, ivory, forest ink, and generated warm navigation mark",
        "tags": {"consumer", "craft", "warm", "clear"},
        "rule": "craft_earth",
    },
    {"text": "blueprint navy, drafting white, graphite, measured orange construction cues, and masked drawing layers", "tags": {"creative", "hardware", "precise", "cool"}},
    {"text": "cloud white, basalt text, sea-glass green, maroon consequence states, and shallow translucent depth cues", "tags": {"trust", "consumer", "quiet", "clear"}},
    {
        "text": "oxide red, bone, blackened steel, and generated completion indicator",
        "tags": {"industrial", "tactile", "warm", "signal"},
        "rule": "industrial_warning",
    },
    {
        "text": "museum gray, warm white, deep neutral text, and generated accession mark",
        "tags": {"museum", "premium", "archive", "quiet"},
        "rule": "museum_jewel",
    },
    {
        "text": "paper white, ink black, generated annotation highlight, and generated legal-note flag",
        "tags": {"paper", "civic", "clear", "trust"},
        "rule": "warm_paper_accent",
    },
    {"text": "graphite green, mist, matte nickel, clipped orange active controls, and non-glossy reflection edges", "tags": {"hardware", "operational", "cool", "tactile"}},
    {"text": "linen, espresso ink, eucalyptus gray, small raspberry selection states, and a quiet fabric-grain pattern", "tags": {"consumer", "premium", "warm", "quiet"}},
    {
        "text": "off-black, moon white, generated muted data hue, and generated diff indicators",
        "tags": {"market", "data", "dense", "signal"},
        "rule": "market_diff",
    },
    {"text": "alabaster, slate ink, reservoir blue, and restrained terracotta decisions", "tags": {"civic", "editorial", "trust", "spacious"}},
    {
        "text": "cool parchment, iron, generated faded field hue, and generated marginalia",
        "tags": {"archive", "editorial", "paper", "precise"},
        "rule": "archive_annotation",
    },
    {
        "text": "white plastic, graphite rubber, generated clean science blue, and generated hazard amber",
        "tags": {"science", "hardware", "clear", "trust"},
        "rule": "science_clean",
    },
    {
        "text": "midnight navy, porcelain text, generated electric utility color, and restrained red incident marks",
        "tags": {"dark", "cool", "data", "signal", "operational"},
        "rule": "dark_signal",
    },
    {
        "text": "deep plum, fog white, generated sharp green status, and muted cobalt controls",
        "tags": {"dark", "creative", "premium", "signal", "clear"},
        "rule": "dark_jewel_signal",
    },
    {
        "text": "forest black, mist gray, generated chlorophyll action color, and soft blue trust cue",
        "tags": {"dark", "consumer", "trust", "clear", "premium"},
        "rule": "dark_consumer",
    },
    {
        "text": "ink navy, white enamel, generated civic cyan, and vermilion emergency states",
        "tags": {"dark", "civic", "trust", "clear", "signal"},
        "rule": "dark_civic",
    },
    {
        "text": "carbon violet, ice gray, generated ultraviolet annotation, and acid lime confirmation",
        "tags": {"dark", "editorial", "premium", "creative", "signal"},
        "rule": "dark_chromatic",
    },
    {
        "text": "deep teal, chalk text, generated coral action, and steel-blue secondary controls",
        "tags": {"dark", "cool", "consumer", "operational", "clear"},
        "rule": "dark_consumer",
    },
    {
        "text": "strict monochrome: optic white field, ink black text, neutral gray panels, silver keylines, and charcoal active states",
        "tags": {"clear", "classic", "monochrome", "neutral", "precise", "quiet"},
    },
    {
        "text": "reverse monochrome: off-black base, warm white text, graphite panels, steel-gray rails, and white active controls",
        "tags": {"classic", "dark", "monochrome", "neutral", "operational", "precise"},
    },
]

ACCENT_BEHAVIOR = [
    {"text": "bright color is capped at 8% of the screen and reserved for action or state", "tags": {"clear", "operational", "quiet", "trust"}},
    {"text": "accent appears as thin rules, small badges, and selected controls rather than large fills", "tags": {"precise", "editorial", "archive", "premium"}},
    {"text": "warnings and destructive actions use separate hues from the primary action color", "tags": {"civic", "data", "trust", "operational"}},
    {"text": "use colored surfaces or tonal gradients only for transient states, never as decorative background fields", "tags": {"clear", "data", "quiet", "operational"}},
    {"text": "one vivid diagnostic color or narrow heat-gradient can spike against otherwise muted surfaces", "tags": {"hardware", "signal", "data", "industrial"}},
    {"text": "accent color should feel like ink, tape, enamel, or signal paint, not a glow", "tags": {"analog", "craft", "hardware", "paper"}},
    {"text": "one assertive hue may own active controls, rails, and state markers when the base stays disciplined", "tags": {"chromatic", "dark", "signal", "creative"}},
    {"text": "high-chroma color is allowed to define the system if it is tied to state, orientation, or command priority", "tags": {"chromatic", "data", "operational", "signal"}},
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
    {"text": "duplex system: sturdy serif for records, rational sans for actions, mono for IDs", "tags": {"archive", "paper", "data", "trust"}},
    {"text": "DIN-like utility sans with tabular figures and strong uppercase wayfinding labels", "tags": {"map", "industrial", "operational", "signal"}},
    {"text": "soft humanist sans with numbered steps, spacious forms, and explicit helper text", "tags": {"accessibility", "civic", "consumer", "trust"}},
    {"text": "narrow technical sans for dense controls paired with wider reading text", "tags": {"data", "dense", "market", "precise"}},
    {"text": "book serif for long explanations with compact sans labels and visible anchors", "tags": {"editorial", "paper", "spacious", "trust"}},
    {"text": "low-contrast slab accents for section identity, restrained sans for all controls", "tags": {"craft", "warm", "premium", "tactile"}},
    {"text": "monospace numerals and IDs embedded inside an otherwise warm product sans", "tags": {"consumer", "data", "clear", "trust"}},
    {"text": "condensed industrial headings with generous tracking and plain body copy", "tags": {"hardware", "industrial", "operational", "precise"}},
    {"text": "museum label typography: refined serif names, sans metadata, and quiet captions", "tags": {"museum", "archive", "premium", "quiet"}},
    {"text": "scientific report stack with readable sans, disciplined subscripts, and unit-aware labels", "tags": {"science", "data", "precise", "trust"}},
    {"text": "editorial grotesk with subtle width contrast between navigation and article text", "tags": {"editorial", "creative", "premium", "clear"}},
    {"text": "plain civic sans with bold only for consequence and route-change information", "tags": {"civic", "map", "clear", "signal"}},
    {"text": "command-line inspired mono accents limited to logs, coordinates, and timestamps", "tags": {"data", "hardware", "operational", "cool"}},
    {"text": "rounded humanist sans used with square controls to avoid soft-app sweetness", "tags": {"consumer", "clear", "warm", "trust"}},
    {"text": "compact catalog typography with small caps, accession codes, and high-legibility captions", "tags": {"archive", "museum", "dense", "precise"}},
    {"text": "architectural lettering attitude through precise sans, wide numerals, and measured labels", "tags": {"creative", "hardware", "precise", "spacious"}},
    {"text": "financial terminal type with stable digits, terse headings, and calmer body copy", "tags": {"market", "data", "dense", "operational"}},
    {"text": "instructional typography with clear hierarchy, generous line height, and visible examples", "tags": {"accessibility", "civic", "paper", "clear"}},
    {"text": "premium retail sans with crisp captions, restrained weight jumps, and tabular comparison numbers", "tags": {"consumer", "premium", "quiet", "clear"}},
    {"text": "field-note mix of legible sans, occasional italic annotations, and compact measurement labels", "tags": {"analog", "science", "paper", "precise"}},
]

LAYOUTS = [
    {"text": "asymmetric 12-column grid with a persistent context rail and dense content lanes", "tags": {"dense", "data", "operational", "modular"}},
    {"text": "full-width bands, thin section dividers, compact interactive islands, and transparent overlay slots", "tags": {"civic", "clear", "spacious", "trust"}},
    {"text": "editorial stack with oversized first object, masked media layers, and precise supporting controls", "tags": {"editorial", "premium", "spacious", "paper"}},
    {"text": "split workbench: primary canvas, right-side inspector, and bottom status strip", "tags": {"creative", "hardware", "operational", "tactile"}},
    {"text": "ledger-like rows, sticky filters, and measured gutters instead of floating cards", "tags": {"archive", "data", "paper", "dense"}},
    {"text": "map-deck layout with overview pane, route list, and anchored detail drawer", "tags": {"map", "data", "operational", "precise"}},
    {"text": "modular panel grid with hairline dividers and strong alignment anchors", "tags": {"modular", "data", "precise", "clear"}},
    {"text": "catalog layout with image-led rhythm, compact facets, and provenance side notes", "tags": {"museum", "archive", "premium", "editorial"}},
    {"text": "single-page tool layout with sticky command bar and progressive detail panes", "tags": {"operational", "clear", "tactile", "dense"}},
    {"text": "mobile-first stacked controls that expand into layered instrument panels on desktop", "tags": {"clear", "consumer", "operational", "spacious"}},
    {"text": "dashboard grid with calm gutters, fixed-height status cells, and no nested cards", "tags": {"data", "dense", "market", "precise"}},
    {"text": "portfolio-browser layout with quiet whitespace, sharp captions, and grounded navigation", "tags": {"creative", "editorial", "premium", "spacious"}},
]

SURFACES = [
    {"text": "matte panels with 1px borders, shallow shadows only for active overlays, and a clear depth scale", "tags": {"clear", "operational", "quiet", "trust"}},
    {"text": "paper-like surfaces with visible dividers, stamp-like labels, honest grain, and no faux texture", "tags": {"archive", "paper", "analog", "editorial"}},
    {"text": "enamel or powder-coated hardware feel with beveled focus states kept subtle", "tags": {"hardware", "industrial", "tactile", "signal"}},
    {"text": "flat editorial surfaces with typographic contrast carrying most hierarchy", "tags": {"editorial", "premium", "spacious", "quiet"}},
    {"text": "dense table surfaces with alternating row tint under 4% contrast delta", "tags": {"data", "dense", "market", "operational"}},
    {"text": "modular sheets with clipped corners on only one recurring component type", "tags": {"creative", "modular", "precise", "tactile"}},
    {"text": "public-service panels with high contrast, clear grouping, broad tap targets, and transparent status overlays", "tags": {"civic", "clear", "trust", "spacious"}},
    {"text": "catalog plinths: white space, low borders, milk-glass depth, and metadata placed outside image areas", "tags": {"museum", "premium", "archive", "quiet"}},
    {"text": "dark solid planes with crisp dividers and colored state rails", "tags": {"dark", "cool", "data", "signal"}},
    {"text": "split-tone utility surfaces where action zones are colored but content remains neutral", "tags": {"clear", "consumer", "operational", "signal"}},
    {"text": "inset control wells with plain backgrounds and high-contrast active outlines", "tags": {"hardware", "precise", "trust", "tactile"}},
    {"text": "chromatic side rails or masked gradients paired with quiet reading surfaces", "tags": {"creative", "editorial", "premium", "clear"}},
    {"text": "black instrument panels with brass, nickel, or enamel dividers and vivid state inserts", "tags": {"archive", "dark", "hardware", "museum", "signal"}},
    {"text": "severe high-contrast planes where one saturated structural color replaces polite neutrals", "tags": {"chromatic", "dark", "creative", "precise", "signal"}},
    {"text": "embossed control surfaces with inset highlight edges, dark lower bevels, and flat content zones", "tags": {"hardware", "tactile", "premium", "precise"}},
    {"text": "metallic gradient controls with white highlight stops, restrained borders, and non-decorative state roles", "tags": {"premium", "hardware", "signal", "tactile"}},
    {"text": "pressed paper or leather-like panels with shallow debossed labels and clean digital content fields", "tags": {"craft", "archive", "tactile", "warm"}},
]

MOTIFS = [
    {"text": "registration marks and crop ticks", "tags": {"archive", "analog", "editorial", "precise"}},
    {"text": "topographic contour lines used as low-contrast separators", "tags": {"map", "analog", "quiet", "operational"}},
    {"text": "receipt tape rhythm and ledger row numbering", "tags": {"archive", "paper", "data", "dense"}},
    {"text": "calibration ticks, rulers, and small coordinate labels", "tags": {"hardware", "map", "science", "precise"}},
    {"text": "museum accession numbers and placard-like captions", "tags": {"museum", "archive", "editorial", "trust"}},
    {"text": "route fragments, waypoint dots, and compass-like orientation marks", "tags": {"map", "operational", "signal", "data"}},
    {"text": "status LEDs translated into flat dots, tiny glow rings, and inline labels", "tags": {"hardware", "data", "signal", "operational"}},
    {"text": "stitched or taped separators rendered as simple CSS borders", "tags": {"craft", "analog", "tactile", "warm"}},
    {"text": "embossed seals, inset cartouches, and shallow stamped labels used only for provenance or state", "tags": {"archive", "premium", "tactile", "museum"}},
    {"text": "lab sample IDs, specimen bands, and tiny measurement scales", "tags": {"science", "data", "archive", "precise"}},
    {"text": "thumbnail contact sheets with strong captions and batch markers", "tags": {"creative", "editorial", "modular", "premium"}},
    {"text": "fold indicators and page tabs without skeuomorphic paper shadows", "tags": {"paper", "archive", "tactile", "quiet"}},
    {"text": "warning chevrons used only in blocked or destructive states", "tags": {"industrial", "hardware", "signal", "operational"}},
    {"text": "subtle chart baselines and reference bands behind quantitative content", "tags": {"data", "market", "clear", "precise"}},
    {"text": "small maker marks, edition tags, and object provenance chips", "tags": {"craft", "premium", "consumer", "archive"}},
    {"text": "slanted status tickets, instrument serials, and live readout brackets", "tags": {"archive", "dark", "hardware", "signal"}},
    {"text": "oversized color-coded rails that behave like navigation hardware, not decoration", "tags": {"chromatic", "creative", "operational", "signal"}},
]

INTERACTIONS = [
    {"text": "snappy focus rings with visible offset and no color-only state changes", "tags": {"clear", "civic", "trust", "operational"}},
    {"text": "pressed states feel tactile through border and transform changes under 1px", "tags": {"hardware", "tactile", "operational", "craft"}},
    {"text": "active states use shallow inset relief, highlight-to-shadow edges, and text labels rather than glow alone", "tags": {"hardware", "tactile", "premium", "clear"}},
    {"text": "hover states change border weight or background tint before changing hue", "tags": {"quiet", "precise", "premium", "clear"}},
    {"text": "progressive reveal uses height and opacity under 180ms with reduced-motion fallback", "tags": {"clear", "consumer", "spacious", "trust"}},
    {"text": "state language is explicit: idle, selected, pending, warning, blocked, complete", "tags": {"data", "operational", "civic", "market"}},
    {"text": "segmented controls have a visible active plate and persistent labels", "tags": {"data", "hardware", "clear", "operational"}},
    {"text": "filters and facets update in place with quiet count changes, not celebratory motion", "tags": {"consumer", "archive", "market", "quiet"}},
    {"text": "drag or scrub interactions show coordinate feedback near the pointer", "tags": {"creative", "map", "hardware", "precise"}},
    {"text": "empty states offer the next operational step, not illustration-led encouragement", "tags": {"operational", "civic", "data", "clear"}},
    {"text": "selection states use shape, icon, and label changes in addition to accent color", "tags": {"trust", "clear", "accessibility", "consumer"}},
    {"text": "active controls swap icon weight, label tone, and rail color together", "tags": {"clear", "signal", "premium", "accessibility"}},
    {"text": "keyboard navigation exposes row, panel, or canvas position without extra decoration", "tags": {"data", "dense", "operational", "accessibility"}},
    {"text": "status changes latch until acknowledged when the consequence is operational", "tags": {"civic", "trust", "signal", "operational"}},
    {"text": "dark-mode interactions brighten edges and text before increasing surface color", "tags": {"dark", "cool", "data", "precise"}},
]

COMPOSITION_RULES = [
    {"text": "prefer borders, spacing, and shallow depth over heavy shadows", "tags": {"quiet", "clear", "paper", "operational"}},
    {"text": "keep radius modest: 2px to 8px, with one sharper signature component", "tags": {"precise", "hardware", "editorial", "modular"}},
    {"text": "avoid centered hero symmetry unless the domain specifically needs ceremony", "tags": {"editorial", "creative", "operational", "archive"}},
    {"text": "make controls compact but keep hit targets accessible", "tags": {"dense", "data", "market", "operational"}},
    {"text": "align decorative motifs to real grid lines or data boundaries", "tags": {"precise", "map", "data", "archive"}},
    {"text": "let the primary object or workflow appear in the first viewport", "tags": {"consumer", "creative", "premium", "clear"}},
    {"text": "use whitespace as grouping, not as a replacement for hierarchy", "tags": {"spacious", "editorial", "premium", "trust"}},
    {"text": "cap simultaneous accent hues at two plus neutral state colors", "tags": {"clear", "signal", "trust", "quiet"}},
    {"text": "do not put cards inside cards; use bands, panels, or rows instead", "tags": {"modular", "operational", "data", "clear"}},
    {"text": "reserve illustration, pattern, and texture for content or state, not generic decoration", "tags": {"civic", "consumer", "trust", "premium"}},
    {"text": "make tables and lists feel intentionally designed, not default browser output", "tags": {"data", "dense", "archive", "market"}},
    {"text": "give one recurring element an unexpected silhouette without spreading it everywhere", "tags": {"creative", "tactile", "premium", "editorial"}},
]

CONSTRAINTS = [
    {"text": "avoid glassmorphism and blurred translucent panels", "tags": {"clear", "trust", "operational", "premium"}},
    {"text": "avoid purple-blue gradient dominance", "tags": {"clear", "quiet", "consumer", "civic"}},
    {"text": "avoid bright color covering large surfaces", "tags": {"signal", "data", "trust", "premium"}},
    {"text": "avoid rounded pill overload", "tags": {"precise", "hardware", "editorial", "operational"}},
    {"text": "avoid decorative whitespace that reduces workflow density", "tags": {"dense", "data", "operational", "market"}},
    {"text": "avoid faux skeuomorphic textures; imply material through rhythm, edges, grain, and restrained sheen", "tags": {"analog", "paper", "hardware", "craft"}},
    {"text": "avoid cute empty states unless the user explicitly asks for playful tone", "tags": {"civic", "operational", "trust", "archive"}},
    {"text": "avoid tiny low-contrast metadata", "tags": {"archive", "museum", "data", "accessibility"}},
    {"text": "avoid hover-only affordances for important actions", "tags": {"consumer", "civic", "trust", "accessibility"}},
    {"text": "avoid oversized marketing hero type inside tool surfaces", "tags": {"operational", "data", "dense", "clear"}},
    {"text": "avoid one-note beige, slate, or purple palettes", "tags": {"quiet", "premium", "clear", "consumer"}},
    {"text": "avoid motion that changes layout while the user is scanning data", "tags": {"data", "market", "operational", "trust"}},
    {"text": "avoid beige as the default refuge; if warm neutrals appear, interrupt them with cool, dark, or high-chroma structure", "tags": {"warm", "paper", "neutral", "clear"}},
    {"text": "avoid making every bold direction merely a tiny accent on neutral cards", "tags": {"chromatic", "dark", "signal", "creative"}},
]

GLOBAL_CONSTRAINTS = [
    "make at least one design axis feel specific and memorable: palette contrast, typography, geometry, material language, or component signature",
    "review palette harmony before finalizing; if colors clash by hue relationship, temperature, saturation, or value, adjust the problematic colors while preserving the concept",
]

ERA_ATTITUDES = [
    {"text": "early web pragmatism translated through modern accessibility, spacing, and explicit layer depth", "tags": {"clear", "data", "operational", "archive"}},
    {"text": "mid-century institutional order without nostalgic furniture-store cues", "tags": {"civic", "trust", "neutral", "precise"}},
    {"text": "post-industrial workshop discipline with crisp digital affordances", "tags": {"hardware", "industrial", "tactile", "operational"}},
    {"text": "contemporary editorial restraint with only one dramatic scale shift", "tags": {"editorial", "premium", "spacious", "quiet"}},
    {"text": "near-future control room language without neon spectacle", "tags": {"data", "signal", "cool", "operational"}},
    {"text": "library catalog logic reinterpreted for fast product workflows", "tags": {"archive", "paper", "trust", "dense"}},
    {"text": "scientific field-note clarity with practical annotation systems", "tags": {"science", "analog", "data", "precise"}},
    {"text": "utility-first mobile OS calm with stronger typographic ownership and translucent hierarchy cues", "tags": {"consumer", "clear", "spacious", "trust"}},
    {"text": "maker-tool directness with exposed states and visible structure", "tags": {"creative", "hardware", "modular", "tactile"}},
    {"text": "museum conservation calm with careful object-first hierarchy", "tags": {"museum", "archive", "premium", "quiet"}},
    {"text": "transit-information confidence with rapid scanning and redundant cues", "tags": {"map", "civic", "clear", "signal"}},
    {"text": "financial-floor density softened by deliberate negative space", "tags": {"market", "data", "dense", "precise"}},
    {"text": "craft publication warmth with rigorous component rules", "tags": {"craft", "editorial", "warm", "premium"}},
    {"text": "minimal operating-system shell with domain-specific texture in details", "tags": {"clear", "neutral", "operational", "modular"}},
    {"text": "broadcast graphics discipline adapted to non-entertainment data", "tags": {"data", "signal", "editorial", "clear"}},
    {"text": "warehouse labeling and inventory language refined into a calm interface", "tags": {"industrial", "archive", "dense", "operational"}},
    {"text": "architectural drawing restraint with measured whitespace and notations", "tags": {"precise", "analog", "premium", "spacious"}},
    {"text": "specialist instrument panel logic with humane defaults", "tags": {"hardware", "data", "trust", "operational"}},
]

REFERENCE_DOMAINS = [
    {"text": "rail timetable systems, platform signage, and transfer diagrams", "tags": {"map", "civic", "clear", "data"}},
    {"text": "conservation labels, collection databases, and archival binders", "tags": {"museum", "archive", "paper", "trust"}},
    {"text": "lab instruments, sample trays, and calibrated measurement sheets", "tags": {"science", "hardware", "precise", "data"}},
    {"text": "shipping manifests, crate marks, and customs paperwork", "tags": {"industrial", "archive", "dense", "operational"}},
    {"text": "professional camera interfaces and contact-sheet review flows", "tags": {"creative", "data", "precise", "premium"}},
    {"text": "weather stations, marine charts, and emergency bulletins", "tags": {"map", "signal", "civic", "operational"}},
    {"text": "book indexes, footnote systems, and marginalia conventions", "tags": {"editorial", "paper", "archive", "quiet"}},
    {"text": "atelier inventory, edition certificates, and workshop labels", "tags": {"craft", "premium", "analog", "warm"}},
    {"text": "trading blotters, watchlists, and risk dashboards", "tags": {"market", "data", "dense", "signal"}},
    {"text": "public benefit forms, service directories, and status notices", "tags": {"civic", "trust", "clear", "operational"}},
    {"text": "CAD side panels, layer controls, and measured drawing sets", "tags": {"creative", "precise", "modular", "hardware"}},
    {"text": "retail shelf systems, fit guides, and comparison matrices", "tags": {"consumer", "clear", "premium", "trust"}},
    {"text": "incident command boards, runbooks, and readiness checklists", "tags": {"operational", "signal", "dense", "trust"}},
    {"text": "botanical catalogs, specimen tags, and research appendices", "tags": {"science", "paper", "archive", "warm"}},
    {"text": "broadcast lower-thirds, scoreboards, and live-update straps", "tags": {"data", "signal", "editorial", "clear"}},
    {"text": "workshop jigs, tool labels, and material swatch boards", "tags": {"craft", "hardware", "tactile", "modular"}},
    {"text": "airport operations screens, gate boards, and maintenance logs", "tags": {"map", "industrial", "data", "operational"}},
    {"text": "legal exhibit packets, indexes, and stamped review copies", "tags": {"archive", "paper", "trust", "dense"}},
]

MATERIAL_LANGUAGE = [
    {"text": "uncoated paper, ink density, and clean fold logic", "tags": {"paper", "analog", "archive", "warm"}},
    {"text": "powder-coated metal edges with flat digital surfaces", "tags": {"hardware", "industrial", "tactile", "cool"}},
    {"text": "ceramic white fields with graphite rules, enamel-like controls, and opaque milk-glass depth", "tags": {"premium", "clear", "hardware", "quiet"}},
    {"text": "library board, linen tape, and catalog-card restraint", "tags": {"archive", "paper", "craft", "quiet"}},
    {"text": "matte glass only as solid color, with no blur or transparency trick", "tags": {"premium", "clear", "cool", "trust"}},
    {"text": "rubberized control surfaces and crisp screen-printed labels", "tags": {"hardware", "tactile", "industrial", "operational"}},
    {"text": "recycled packaging fiber balanced by sharp digital icons", "tags": {"craft", "consumer", "paper", "warm"}},
    {"text": "anodized aluminum, dark etched labels, and precise dividers", "tags": {"hardware", "premium", "precise", "cool"}},
    {"text": "newsprint rhythm without fake aging or sepia wash", "tags": {"editorial", "paper", "archive", "dense"}},
    {"text": "whiteboard planning marks translated into disciplined UI annotation", "tags": {"creative", "clear", "modular", "operational"}},
    {"text": "transit vinyl, reflective tape accents, robust wayfinding color, and route gradients", "tags": {"map", "civic", "signal", "clear"}},
    {"text": "clinical plastics, sealed seams, frosted-glass separators, and approachable warmth", "tags": {"science", "trust", "clear", "cool"}},
    {"text": "canvas labels, stamped edition marks, restrained textile cues, and visible fiber grain", "tags": {"craft", "analog", "premium", "warm"}},
    {"text": "dense black terminal surfaces softened by high-quality typography", "tags": {"data", "market", "dense", "cool"}},
    {"text": "museum plinth neutrality with tactile metadata outside objects", "tags": {"museum", "premium", "quiet", "archive"}},
    {"text": "map paper, waterproof field labels, and durable status markings", "tags": {"map", "analog", "operational", "signal"}},
    {"text": "brushed metal, white-highlight gradients, and shallow embossed component edges", "tags": {"hardware", "premium", "tactile", "precise"}},
    {"text": "lacquered dark surfaces with gilded gradient rules and debossed labels", "tags": {"dark", "archive", "premium", "tactile"}},
    {"text": "pressed paper stock with blind-embossed section marks and restrained ink color", "tags": {"paper", "craft", "archive", "quiet"}},
]

GEOMETRY_SYSTEMS = [
    {"text": "rectilinear grid with occasional tabbed interruptions", "tags": {"modular", "archive", "precise", "paper"}},
    {"text": "narrow vertical rails and strong horizontal scan lines", "tags": {"data", "dense", "operational", "clear"}},
    {"text": "soft rectangular geometry with squared-off active states", "tags": {"consumer", "trust", "clear", "quiet"}},
    {"text": "instrument bezels, inset tracks, and compact corner indicators", "tags": {"hardware", "tactile", "signal", "operational"}},
    {"text": "wide editorial columns interrupted by narrow metadata gutters and masked media layers", "tags": {"editorial", "premium", "spacious", "archive"}},
    {"text": "map-like nodes, route lines, gradient elevation bands, and anchored detail panels", "tags": {"map", "data", "signal", "precise"}},
    {"text": "dense row modules with stable heights and strict left edges", "tags": {"data", "market", "dense", "precise"}},
    {"text": "asymmetric masonry only for content previews, not core controls", "tags": {"creative", "editorial", "premium", "spacious"}},
    {"text": "stepped panels that imply progression through a workflow", "tags": {"operational", "clear", "modular", "trust"}},
    {"text": "thin framed zones with labels crossing the border line", "tags": {"science", "archive", "analog", "precise"}},
    {"text": "chunky utility buttons paired with refined content typography", "tags": {"hardware", "consumer", "tactile", "clear"}},
    {"text": "compact cardless strips, dividers, and keyed identifiers", "tags": {"archive", "data", "dense", "paper"}},
    {"text": "large calm panes with small precise tools docked to edges", "tags": {"creative", "spacious", "premium", "modular"}},
    {"text": "ticket-like sections with clipped index tabs used sparingly", "tags": {"civic", "paper", "clear", "tactile"}},
    {"text": "orthographic drawing geometry with coordinates and alignment marks", "tags": {"precise", "analog", "hardware", "creative"}},
    {"text": "product-comparison columns with fixed action bands", "tags": {"consumer", "clear", "trust", "operational"}},
]

DENSITY_RHYTHMS = [
    {"text": "high-density information above the fold with generous reading lanes below", "tags": {"dense", "data", "editorial", "clear"}},
    {"text": "low-density decision surface with detail revealed in anchored drawers", "tags": {"spacious", "consumer", "trust", "clear"}},
    {"text": "medium-density operational grid with predictable repeatable row rhythm", "tags": {"operational", "data", "modular", "precise"}},
    {"text": "compact controls around a spacious primary artifact or canvas", "tags": {"creative", "premium", "spacious", "tactile"}},
    {"text": "dense filter area paired with quiet results presentation", "tags": {"consumer", "archive", "market", "clear"}},
    {"text": "large typography only for object names, never for routine controls", "tags": {"premium", "editorial", "quiet", "trust"}},
    {"text": "tight metadata clusters with comfortable body-copy line height", "tags": {"archive", "paper", "dense", "editorial"}},
    {"text": "status-first density where system health is always one glance away", "tags": {"hardware", "data", "signal", "operational"}},
    {"text": "mobile density reduced through stacking, not hidden functionality", "tags": {"consumer", "clear", "trust", "spacious"}},
    {"text": "data-dense tables paired with summary bands that slow the eye", "tags": {"market", "data", "dense", "clear"}},
    {"text": "calm catalog rhythm with one repeated content ratio", "tags": {"museum", "archive", "premium", "quiet"}},
    {"text": "workflow density increases only after the user selects a specific item", "tags": {"operational", "clear", "modular", "trust"}},
]

IMAGE_TREATMENTS = [
    {"text": "documentary product images with exact cropping, reflection control, and visible scale cues", "tags": {"consumer", "premium", "clear", "trust"}},
    {"text": "artifact scans, contact sheets, and caption-first image blocks", "tags": {"archive", "museum", "editorial", "paper"}},
    {"text": "diagrammatic overlays on real imagery, never decorative abstraction alone", "tags": {"map", "science", "data", "precise"}},
    {"text": "monochrome thumbnails with color restored only for selected or critical items", "tags": {"data", "quiet", "premium", "precise"}},
    {"text": "sharp object cutouts on flat fields with metadata outside the image", "tags": {"consumer", "premium", "clear", "spacious"}},
    {"text": "calibration bars, scale strips, and reference markers around media", "tags": {"hardware", "science", "archive", "precise"}},
    {"text": "inline schematic snippets that explain relationships between components", "tags": {"hardware", "operational", "data", "clear"}},
    {"text": "small field-photo strips with timestamps and location labels", "tags": {"map", "analog", "operational", "archive"}},
    {"text": "editorial hero imagery kept full-bleed only when the product remains inspectable", "tags": {"editorial", "premium", "consumer", "spacious"}},
    {"text": "no decorative stock imagery; visual assets must carry object, state, or evidence", "tags": {"civic", "trust", "operational", "clear"}},
    {"text": "image grids use fixed ratios, stable captions, and consistent mask shapes to prevent layout jumping", "tags": {"creative", "consumer", "modular", "trust"}},
    {"text": "charts and images share a common caption, gradient scale, and annotation grammar", "tags": {"data", "editorial", "precise", "clear"}},
]

ICONOGRAPHY = [
    {"text": "line icons with squared terminals and filled status dots", "tags": {"hardware", "data", "signal", "precise"}},
    {"text": "official-feeling pictograms with redundant text for critical actions", "tags": {"civic", "trust", "clear", "accessibility"}},
    {"text": "tiny catalog glyphs used only for type, provenance, and state", "tags": {"archive", "museum", "paper", "quiet"}},
    {"text": "navigation icons borrow from maps: pins, bearings, routes, and layers", "tags": {"map", "operational", "signal", "clear"}},
    {"text": "icons are secondary to labels except in compact expert toolbars", "tags": {"operational", "data", "clear", "trust"}},
    {"text": "solid geometric icons for actions, outline icons for metadata", "tags": {"consumer", "clear", "modular", "premium"}},
    {"text": "hand-touched maker marks appear as badges, not as primary controls", "tags": {"craft", "analog", "premium", "tactile"}},
    {"text": "technical icons sit in measured square cells with visible active states", "tags": {"hardware", "precise", "operational", "dense"}},
    {"text": "editorial arrows, brackets, and reference marks replace generic sparkles", "tags": {"editorial", "archive", "paper", "precise"}},
    {"text": "status icons always pair shape and color: dot, triangle, slash, or check", "tags": {"data", "accessibility", "signal", "trust"}},
    {"text": "thin utility icons become bolder only at selected or destructive states", "tags": {"quiet", "premium", "clear", "precise"}},
    {"text": "icon set avoids novelty metaphors and stays literal to the domain workflow", "tags": {"operational", "trust", "civic", "clear"}},
]

DATA_VISUALIZATION = [
    {"text": "microcharts use baselines and labels before decorative color or gradients", "tags": {"data", "market", "precise", "clear"}},
    {"text": "status summaries group by severity, then recency, then owner", "tags": {"operational", "data", "trust", "dense"}},
    {"text": "maps prioritize route hierarchy and selected item context over area fills", "tags": {"map", "data", "signal", "clear"}},
    {"text": "tables have pinned identifiers, tabular numerals, and visible sort state", "tags": {"data", "dense", "market", "precise"}},
    {"text": "sparklines are allowed only with explicit latest-value labels", "tags": {"data", "trust", "clear", "market"}},
    {"text": "qualitative metadata is grouped like labels rather than decorative chips", "tags": {"archive", "museum", "paper", "quiet"}},
    {"text": "comparison views show deltas with words, sign, and color together", "tags": {"consumer", "trust", "data", "accessibility"}},
    {"text": "scientific quantities keep units attached and uncertainty visible", "tags": {"science", "data", "precise", "trust"}},
    {"text": "trend displays separate signal gradients from alerting so warning color stays meaningful", "tags": {"signal", "operational", "data", "clear"}},
    {"text": "empty chart states preserve axes or expected scale when possible", "tags": {"data", "clear", "trust", "operational"}},
]

MOTION_SYSTEMS = [
    {"text": "motion is mostly spatial: drawers, trays, and docked panels move predictably", "tags": {"operational", "modular", "clear", "trust"}},
    {"text": "state changes use brief opacity, border, and sheen transitions under 160ms", "tags": {"quiet", "clear", "premium", "precise"}},
    {"text": "instrument feedback is immediate and tactile with no elastic bounce", "tags": {"hardware", "tactile", "operational", "signal"}},
    {"text": "editorial transitions are calm fades tied to reading order", "tags": {"editorial", "paper", "spacious", "quiet"}},
    {"text": "map transitions preserve orientation by keeping anchors visible", "tags": {"map", "operational", "trust", "clear"}},
    {"text": "data updates pulse only the changed value, never the whole panel", "tags": {"data", "market", "dense", "precise"}},
    {"text": "mobile panels use bottom-sheet motion with persistent close affordances", "tags": {"consumer", "clear", "trust", "spacious"}},
    {"text": "loading states show skeleton structure only when final layout is stable", "tags": {"clear", "operational", "trust", "data"}},
    {"text": "creative tools can scrub or preview changes, but commits remain explicit", "tags": {"creative", "hardware", "precise", "tactile"}},
    {"text": "reduced-motion mode keeps all state changes visible through color, shape, and text", "tags": {"accessibility", "trust", "clear", "civic"}},
]

NAVIGATION_MODELS = [
    {"text": "persistent left rail with compact labels and one active workspace", "tags": {"operational", "data", "dense", "modular"}},
    {"text": "top command bar with scoped tabs and anchored filters", "tags": {"consumer", "clear", "trust", "spacious"}},
    {"text": "index-first navigation where search, filters, and results share one plane", "tags": {"archive", "museum", "data", "clear"}},
    {"text": "map-first navigation with list and detail panes synchronized", "tags": {"map", "operational", "data", "precise"}},
    {"text": "canvas-first navigation with inspector and timeline docked to edges", "tags": {"creative", "hardware", "modular", "tactile"}},
    {"text": "task queue navigation organized by urgency and ownership", "tags": {"civic", "operational", "trust", "data"}},
    {"text": "breadcrumb-heavy navigation for deep records and provenance", "tags": {"archive", "paper", "trust", "dense"}},
    {"text": "tabbed sections with no hidden hamburger on desktop", "tags": {"clear", "consumer", "trust", "operational"}},
    {"text": "watchlist navigation that lets users pin, compare, and scan quickly", "tags": {"market", "data", "dense", "signal"}},
    {"text": "object gallery navigation where captions and actions travel with the object", "tags": {"premium", "editorial", "consumer", "museum"}},
]

ACCESSIBILITY_POSTURE = [
    {"text": "minimum 44px touch targets for primary mobile actions", "tags": {"accessibility", "consumer", "trust", "clear"}},
    {"text": "state never relies on color alone; pair color with text, icon, or shape", "tags": {"accessibility", "signal", "trust", "data"}},
    {"text": "dense views keep keyboard focus order identical to visual scan order", "tags": {"accessibility", "dense", "operational", "clear"}},
    {"text": "important metadata must meet readable contrast, even when visually quiet", "tags": {"accessibility", "archive", "data", "trust"}},
    {"text": "motion-sensitive users receive instant state changes with persistent indicators", "tags": {"accessibility", "motion", "trust", "clear"}},
    {"text": "error states name the issue, location, and next valid action", "tags": {"accessibility", "civic", "operational", "trust"}},
    {"text": "tables support scanning with row headers, pinned labels, and visible selected state", "tags": {"accessibility", "data", "dense", "market"}},
    {"text": "forms use labels and helper text outside placeholders", "tags": {"accessibility", "consumer", "civic", "clear"}},
    {"text": "map and spatial cues have list equivalents and text summaries", "tags": {"accessibility", "map", "trust", "operational"}},
    {"text": "expert shortcuts supplement visible controls instead of replacing them", "tags": {"accessibility", "hardware", "creative", "clear"}},
]

COMPONENT_SIGNATURES = [
    {"text": "one signature component uses a clipped index corner while standard panels stay rectangular", "tags": {"modular", "paper", "creative", "precise"}},
    {"text": "primary buttons include a small leading state mark, not only a color fill", "tags": {"signal", "accessibility", "clear", "operational"}},
    {"text": "primary controls use a subtle top-light gradient and inset embossing while secondary controls remain flat", "tags": {"hardware", "tactile", "premium", "signal"}},
    {"text": "filters look like ledger rows with counts fixed to the right edge", "tags": {"archive", "data", "dense", "paper"}},
    {"text": "cards become object plates with metadata outside the image/content frame", "tags": {"museum", "consumer", "premium", "quiet"}},
    {"text": "alerts use a left rule, icon, and plain-language severity label", "tags": {"civic", "trust", "signal", "clear"}},
    {"text": "tabs read like file dividers with active state connected to the content plane", "tags": {"archive", "paper", "operational", "modular"}},
    {"text": "sliders and scrubbers show current value, unit, and min/max marks", "tags": {"hardware", "creative", "data", "precise"}},
    {"text": "tables include a compact status rail before the first text column", "tags": {"data", "market", "dense", "signal"}},
    {"text": "drawers have clear handles, stable widths, and no floating-card stacking", "tags": {"operational", "modular", "clear", "trust"}},
    {"text": "search results show why each result matched using short inline markers", "tags": {"archive", "consumer", "data", "clear"}},
    {"text": "badges are limited to status and provenance, not decorative categories", "tags": {"trust", "archive", "quiet", "premium"}},
    {"text": "status badges feel stamped into the surface with a light upper edge and darker lower edge", "tags": {"archive", "tactile", "premium", "signal"}},
    {"text": "empty states include one primary next action and one diagnostic detail", "tags": {"operational", "civic", "data", "clear"}},
]

WILDCARD_TWISTS = [
    {"text": "introduce a single unexpected non-primary color as a rare annotation mark", "tags": {"creative", "editorial", "signal", "premium"}},
    {"text": "make one utilitarian component feel intentionally over-engineered", "tags": {"hardware", "tactile", "operational", "precise"}},
    {"text": "let captions carry more visual identity than the main headings", "tags": {"archive", "museum", "editorial", "quiet"}},
    {"text": "use a numbering system as a visual motif across navigation and lists", "tags": {"data", "archive", "dense", "precise"}},
    {"text": "include one quiet diagonal or angled cue in an otherwise orthogonal system", "tags": {"map", "signal", "creative", "precise"}},
    {"text": "borrow a print-production detail for digital state feedback", "tags": {"paper", "analog", "editorial", "archive"}},
    {"text": "make warning states unusually calm but unmistakably structured", "tags": {"civic", "trust", "signal", "operational"}},
    {"text": "treat saved items as physical tags attached to rows or objects", "tags": {"consumer", "craft", "archive", "tactile"}},
    {"text": "give loading and pending states a measurable progress grammar", "tags": {"data", "science", "operational", "trust"}},
    {"text": "use a tiny repeating alignment mark to make the layout feel custom", "tags": {"precise", "premium", "modular", "quiet"}},
    {"text": "make selected states feel like inspection, not celebration", "tags": {"museum", "data", "quiet", "trust"}},
    {"text": "add a domain-specific unit system to spacing, labels, or controls", "tags": {"science", "hardware", "map", "precise"}},
]

MODIFIERS = {
    "era_attitude": ERA_ATTITUDES,
    "reference_domain": REFERENCE_DOMAINS,
    "material_language": MATERIAL_LANGUAGE,
    "geometry_system": GEOMETRY_SYSTEMS,
    "density_rhythm": DENSITY_RHYTHMS,
    "image_treatment": IMAGE_TREATMENTS,
    "iconography": ICONOGRAPHY,
    "data_visualization": DATA_VISUALIZATION,
    "motion_system": MOTION_SYSTEMS,
    "navigation_model": NAVIGATION_MODELS,
    "accessibility_posture": ACCESSIBILITY_POSTURE,
    "component_signature": COMPONENT_SIGNATURES,
    "wildcard_twist": WILDCARD_TWISTS,
}

MODIFIERS_INCLUSION_CHANCE = 0.20

PALETTE_FAMILY_WEIGHTS = {
    "dark": 1.35,
    "chromatic": 1.45,
    "cool": 1.10,
    "industrial": 1.15,
    "earth": 0.95,
    "light_neutral": 0.90,
    "warm_paper": 0.68,
}

WARM_PAPER_KEYWORDS = {
    "alabaster",
    "bone",
    "canvas",
    "cream",
    "eggshell",
    "ivory",
    "limestone",
    "linen",
    "oat",
    "paper",
    "parchment",
    "sandstone",
    "vellum",
    "warm white",
}

DARK_PALETTE_KEYWORDS = {
    "blackened",
    "black glass",
    "carbon violet",
    "charcoal, zinc",
    "deep teal",
    "deep indigo",
    "forest black",
    "ink navy",
    "midnight",
    "off-black",
    "soft black",
}

CHROMATIC_PALETTE_KEYWORDS = {
    "aubergine",
    "cobalt",
    "coral",
    "cyan",
    "fuchsia",
    "indigo",
    "lime",
    "magenta",
    "mint",
    "oxblood",
    "raspberry",
    "rose",
    "teal",
    "ultraviolet",
    "vermilion",
    "violet",
}

COLOR_NAME_SWATCHES = [
    ("red", 0, 86, 48),
    ("crimson", 348, 78, 42),
    ("rose", 344, 58, 64),
    ("coral", 14, 82, 62),
    ("vermilion", 10, 82, 48),
    ("terracotta", 18, 52, 44),
    ("orange", 30, 88, 54),
    ("amber", 42, 88, 56),
    ("gold", 48, 78, 52),
    ("yellow", 56, 86, 58),
    ("lime", 82, 82, 54),
    ("olive", 78, 36, 38),
    ("green", 124, 58, 42),
    ("sage", 116, 28, 58),
    ("mint", 150, 52, 66),
    ("teal", 176, 56, 40),
    ("cyan", 190, 76, 52),
    ("sky blue", 204, 70, 62),
    ("blue", 220, 70, 48),
    ("indigo", 244, 54, 42),
    ("violet", 268, 58, 52),
    ("purple", 286, 58, 46),
    ("magenta", 312, 72, 52),
    ("fuchsia", 322, 86, 54),
    ("pink", 336, 72, 66),
    ("raspberry", 336, 72, 42),
    ("brown", 26, 42, 32),
    ("clay", 20, 44, 48),
    ("sand", 42, 34, 70),
    ("slate", 214, 18, 42),
    ("graphite", 220, 10, 24),
]


def normalize_tags(values):
    return set(values or [])


def compatible_items(items, allow, avoid, minimum_overlap=1):
    allow = normalize_tags(allow)
    avoid = normalize_tags(avoid)
    matches = []
    for item in items:
        tags = normalize_tags(item["tags"])
        if tags & avoid:
            continue
        if len(tags & allow) >= minimum_overlap:
            matches.append(item)
    if matches:
        return matches
    if minimum_overlap > 1:
        return compatible_items(items, allow, avoid, minimum_overlap - 1)
    return [item for item in items if not (normalize_tags(item["tags"]) & avoid)] or items


def weighted_pick(rng, items, allow):
    allow = normalize_tags(allow)
    weights = []
    for item in items:
        tag_overlap = len(normalize_tags(item["tags"]) & allow)
        # Keep compatibility meaningful without letting common tags such as
        # clear/trust/quiet make the same axes win every run.
        weights.append(1 + min(tag_overlap, 2) * 0.8 + max(0, tag_overlap - 2) * 0.25)
    return rng.choices(items, weights=weights, k=1)[0]


def pick_compatible(rng, items, allow, avoid, minimum_overlap=1):
    return weighted_pick(rng, compatible_items(items, allow, avoid, minimum_overlap), allow)


def palette_family(item):
    tags = normalize_tags(item["tags"])
    corpus = f"{item['text']} {item.get('rule', '')} {' '.join(tags)}".lower()

    if "dark" in tags or any(keyword in corpus for keyword in DARK_PALETTE_KEYWORDS):
        return "dark"
    if "chromatic" in tags:
        return "chromatic"
    if len({"creative", "museum", "signal"} & tags) >= 2 or (
        any(keyword in corpus for keyword in CHROMATIC_PALETTE_KEYWORDS)
        and len({"premium", "signal", "creative", "museum", "editorial"} & tags) >= 2
    ):
        return "chromatic"
    if any(keyword in corpus for keyword in WARM_PAPER_KEYWORDS):
        return "warm_paper"
    if {"industrial", "hardware"} & tags:
        return "industrial"
    if {"craft", "warm"} <= tags or "earth" in corpus:
        return "earth"
    if "cool" in tags or any(keyword in corpus for keyword in {"blue", "ice", "frost", "slate"}):
        return "cool"
    return "light_neutral"


def pick_palette(rng, allow, avoid):
    pool = compatible_items(PALETTE_BASES, allow, avoid)
    families = {}
    for item in pool:
        families.setdefault(palette_family(item), []).append(item)

    family_names = sorted(families)
    family_weights = [
        PALETTE_FAMILY_WEIGHTS.get(name, 1.0) * (0.5 + math.sqrt(len(families[name])))
        for name in family_names
    ]
    family = rng.choices(family_names, weights=family_weights, k=1)[0]
    return weighted_pick(rng, families[family], allow)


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


def random_hue(rng, hue_ranges):
    ranges = hue_ranges if isinstance(hue_ranges, list) else [hue_ranges]
    weighted_ranges = []
    for start, end in ranges:
        distance = end - start if start <= end else 360 - start + end
        weighted_ranges.append((start, end, distance))

    start, _end, distance = rng.choices(
        weighted_ranges,
        weights=[distance for _start, _end, distance in weighted_ranges],
        k=1,
    )[0]
    return (start + rng.uniform(0, distance)) % 360


def circular_hue_distance(left, right):
    distance = abs(left - right) % 360
    return min(distance, 360 - distance)


def color_name_from_hsl(hue, saturation, lightness):
    if lightness <= 18:
        return "black"
    if lightness >= 88 and saturation <= 24:
        return "white"
    if saturation <= 12:
        if lightness < 35:
            return "graphite"
        if lightness < 70:
            return "gray"
        return "silver"

    def swatch_distance(swatch):
        _name, swatch_hue, swatch_saturation, swatch_lightness = swatch
        hue_distance = circular_hue_distance(hue, swatch_hue) / 180
        saturation_distance = abs(saturation - swatch_saturation) / 100
        lightness_distance = abs(lightness - swatch_lightness) / 100
        return (hue_distance * 3.0) + saturation_distance + lightness_distance

    return min(COLOR_NAME_SWATCHES, key=swatch_distance)[0]


def random_color(rng, hue_ranges, saturation_range, lightness_range):
    hue = random_hue(rng, hue_ranges)
    saturation = rng.uniform(*saturation_range)
    lightness = rng.uniform(*lightness_range)
    return {
        "name": color_name_from_hsl(hue, saturation, lightness),
    }


def color_phrase(rng, label, hue_ranges, saturation_range, lightness_range):
    color = random_color(rng, hue_ranges, saturation_range, lightness_range)
    return f"{label} {color['name']}"


def dynamic_palette_text(rng, palette):
    rule = palette.get("rule")
    if not rule:
        return text(palette)

    if rule == "monochrome_vivid_accent":
        accent = color_phrase(rng, "accent", (0, 360), (78, 96), (45, 60))
        return (
            "limestone, graphite, bone, "
            f"and generated vivid action {accent}; rule: neutral base allows any hue"
        )

    if rule == "warm_neutral_accent":
        accent = color_phrase(rng, "restrained accent", [(8, 42), (150, 188), (326, 352)], (46, 78), (42, 60))
        return (
            "warm grayscale, soft off-white, charcoal text, smoked olive support, "
            f"and generated {accent}; rule: neutral warmth can take a cool or berry accent when used sparingly"
        )

    if rule == "warm_paper_accent":
        annotation = color_phrase(rng, "annotation", [(14, 54), (172, 218), (292, 330)], (48, 78), (42, 62))
        flag = color_phrase(rng, "paper flag", [(35, 62), (96, 142), (350, 18)], (46, 76), (46, 68))
        return (
            "paper neutrals, dark umber or ink text, muted clay structure, "
            f"{annotation}, and {flag}; rule: paper base is not required to stay beige; annotation hue and visible grain should break the warmth"
        )

    if rule == "cool_operational_signal":
        utility = color_phrase(rng, "utility", (185, 224), (45, 72), (36, 54))
        signal = color_phrase(rng, "signal", (18, 38), (70, 92), (48, 62))
        return (
            "cool gray base, off-white panels, dark slate text, "
            f"generated {utility}, and generated {signal}; rule: cool structure plus warm orientation cue or route gradient"
        )

    if rule == "archive_annotation":
        annotation = color_phrase(rng, "archival annotation", [(205, 245), (340, 14)], (48, 76), (38, 56))
        warning = color_phrase(rng, "warning ink", (350, 18), (58, 84), (36, 52))
        return (
            "canvas or parchment base, deep navy or umber text, tobacco linework, "
            f"{annotation}, and {warning}; rule: annotation may be cool or red, but stays ink-like with masked paper layers"
        )

    if rule == "civic_trust":
        utility = color_phrase(rng, "civic utility", (178, 218), (38, 64), (36, 54))
        state = color_phrase(rng, "state color", [(28, 48), (112, 152), (350, 16)], (56, 78), (46, 64))
        return (
            "porcelain or enamel white, slate gray, readable dark text, "
            f"generated {utility}, and generated {state}; rule: cool trust color with state hue chosen by severity, not always amber"
        )

    if rule == "data_telemetry":
        telemetry = color_phrase(rng, "telemetry tint", (172, 220), (62, 92), (44, 62))
        fault = color_phrase(rng, "fault marker", [(292, 326), (346, 12)], (72, 96), (48, 62))
        return (
            "soft black, frost or pearl gray, high-contrast data text, "
            f"generated {telemetry}, and generated {fault}; rule: cold signal plus masked telemetry gradient and sharp exception color"
        )

    if rule == "archive_console_dark":
        live = color_phrase(rng, "live accent", [(76, 112), (172, 204)], (70, 96), (48, 66))
        secondary = color_phrase(rng, "secondary signal", [(176, 210), (38, 52)], (52, 78), (46, 64))
        return (
            "green-black instrument glass, porcelain readouts, aged brass or nickel rules, "
            f"generated {live}, and generated {secondary}; rule: archive can be dark, sharp, and operational rather than paper-beige"
        )

    if rule == "industrial_warning":
        work = color_phrase(rng, "work surface hue", (78, 145), (18, 38), (34, 48))
        warning = color_phrase(rng, "industrial warning", (34, 58), (72, 94), (48, 64))
        return (
            "ash, basalt, ice or bone, blackened steel text, "
            f"generated {work}, and generated {warning}; rule: muted utility plus high-visibility amber/yellow and controlled reflection edges"
        )

    if rule == "industrial_dark_chroma":
        utility = color_phrase(rng, "utility mark", [(182, 224), (258, 292)], (58, 88), (42, 58))
        warning = color_phrase(rng, "hazard mark", [(38, 58), (8, 22)], (76, 96), (48, 64))
        return (
            "oxide black, cold white, gunmetal planes, oxidized copper dividers, "
            f"generated {utility}, and generated {warning}; rule: industrial color may be loud when it behaves like safety hardware"
        )

    if rule == "editorial_high_chroma":
        structure = color_phrase(rng, "structural color", [(204, 236), (272, 310), (338, 12)], (72, 96), (42, 58))
        state = color_phrase(rng, "state color", [(84, 136), (164, 196), (18, 42)], (62, 92), (44, 62))
        return (
            "white or black field, severe ink text, one saturated structural hue, "
            f"generated {structure}, and generated {state}; rule: editorial restraint can still use unapologetic color blocks or hard-stop gradients"
        )

    if rule == "science_clean":
        clean = color_phrase(rng, "clean science blue", (178, 212), (36, 62), (50, 68))
        hazard = color_phrase(rng, "hazard amber", (34, 48), (68, 90), (52, 66))
        return (
            "surgical white, ion gray, graphite rubber text, "
            f"generated {clean}, and generated {hazard}; rule: clinical coolness with frosted-glass separators and readable escalation"
        )

    if rule == "craft_earth":
        natural = color_phrase(rng, "natural hue", [(82, 142), (176, 206), (224, 252)], (22, 54), (30, 52))
        clay = color_phrase(rng, "material emphasis", [(8, 34), (330, 356), (42, 62)], (42, 72), (40, 60))
        return (
            "raw canvas, ivory, walnut or forest ink, "
            f"generated {natural}, and generated {clay}; rule: material color may lean botanical, mineral blue, or clay"
        )

    if rule == "dark_signal":
        utility = color_phrase(rng, "utility signal", [(182, 218), (92, 140)], (62, 88), (46, 62))
        incident = color_phrase(rng, "incident mark", [(348, 16), (24, 42)], (70, 94), (46, 62))
        return (
            "midnight navy or carbon base, porcelain text, low-glare dividers, "
            f"generated {utility}, and generated {incident}; rule: dark mode is functional, not nightclub neon"
        )

    if rule == "dark_jewel_signal":
        status = color_phrase(rng, "status", [(92, 142), (172, 204)], (58, 84), (44, 60))
        control = color_phrase(rng, "control hue", [(218, 252), (286, 326)], (44, 72), (40, 58))
        return (
            "deep plum or ink field, fog-white text, firm neutral rails, "
            f"generated sharp {status}, and generated muted {control}; rule: jewel color carries structure, not decoration"
        )

    if rule == "dark_consumer":
        action = color_phrase(rng, "action", [(8, 22), (92, 144), (176, 206)], (52, 80), (44, 62))
        trust = color_phrase(rng, "trust cue", (194, 224), (36, 62), (48, 66))
        return (
            "forest black or deep teal base, mist panels, readable light text, "
            f"generated {action}, and generated {trust}; rule: consumer warmth can come from contrast and state clarity"
        )

    if rule == "dark_civic":
        civic = color_phrase(rng, "civic utility", (180, 212), (48, 76), (44, 60))
        emergency = color_phrase(rng, "emergency state", [(350, 12), (24, 38)], (70, 92), (46, 62))
        return (
            "ink navy, white enamel text, restrained public-service surfaces, "
            f"generated {civic}, and generated {emergency}; rule: high trust can be dark when contrast is explicit"
        )

    if rule == "dark_chromatic":
        annotation = color_phrase(rng, "annotation", [(252, 292), (304, 334), (72, 104)], (58, 88), (44, 60))
        confirmation = color_phrase(rng, "confirmation", (82, 138), (66, 92), (44, 60))
        return (
            "carbon violet or near-black field, ice gray text, crisp section lines, "
            f"generated {annotation}, and generated {confirmation}; rule: chroma is allowed when the base stays disciplined"
        )

    if rule == "museum_jewel":
        undertone = color_phrase(rng, "archival undertone", (250, 292), (18, 38), (52, 68))
        mark = color_phrase(rng, "accession mark", [(38, 52), (188, 210), (330, 352)], (40, 72), (42, 58))
        return (
            "museum gray, porcelain or warm white, deep neutral text, "
            f"generated {undertone}, and generated {mark}; rule: jewel color is discreet, not decorative"
        )

    if rule == "market_diff":
        base = color_phrase(rng, "muted data hue", (232, 286), (20, 42), (42, 58))
        positive = color_phrase(rng, "positive diff", (94, 146), (62, 86), (42, 56))
        negative = color_phrase(rng, "negative diff", (350, 12), (66, 90), (42, 56))
        return (
            "off-black, moon white, stable graphite grid lines, "
            f"generated {base}, {positive}, and {negative}; rule: diff colors are distinct and numeric-first"
        )

    return text(palette)


def pick_coherent_axis_set(rng, axis_map, allow, avoid, inclusion_chance):
    current_allow = set(allow)
    picked = {}
    tag_counts = Counter(current_allow)

    for key, items in axis_map.items():
        if rng.random() >= inclusion_chance:
            continue

        item = pick_compatible(rng, items, current_allow, avoid, minimum_overlap=2)
        picked[key] = item

        item_tags = normalize_tags(item["tags"])
        tag_counts.update(item_tags)

        # Later axes inherit the emerging direction, so variety still has a spine.
        current_allow |= item_tags

    anchor_tags = [
        tag
        for tag, _count in tag_counts.most_common(12)
        if tag not in avoid
    ]
    return picked, anchor_tags


def main():
    seed = f"{int(time.time() * 1000)}-{os.getpid()}-{uuid.uuid4()}-{secrets.token_hex(12)}"
    rng = random.Random(seed)
    template = rng.choice(STYLE_TEMPLATES)
    allow = set(template["allow"])
    avoid = set(template["avoid"])

    palette = pick_palette(rng, allow, avoid)
    palette_prompt = dynamic_palette_text(rng, palette)
    palette_tags = normalize_tags(palette["tags"])
    combined_allow = allow | palette_tags

    accent = pick_compatible(rng, ACCENT_BEHAVIOR, combined_allow, avoid)
    typography = pick_compatible(rng, TYPOGRAPHY, combined_allow, avoid)
    layout = pick_compatible(rng, LAYOUTS, combined_allow, avoid)
    surface = pick_compatible(rng, SURFACES, combined_allow, avoid)
    motif = pick_compatible(rng, MOTIFS, combined_allow, avoid)
    interaction = pick_compatible(rng, INTERACTIONS, combined_allow, avoid)
    modifiers_items, coherence_tags = pick_coherent_axis_set(
        rng,
        MODIFIERS,
        combined_allow,
        avoid,
        MODIFIERS_INCLUSION_CHANCE,
    )
    modifier_allow = combined_allow | set(coherence_tags)
    composition_rules = pick_many_compatible(rng, COMPOSITION_RULES, modifier_allow, avoid, 3)
    constraints = GLOBAL_CONSTRAINTS + [
        text(constraint)
        for constraint in pick_many_compatible(rng, CONSTRAINTS, modifier_allow, avoid, 3)
    ]
    modifiers = {key: text(item) for key, item in modifiers_items.items()}

    context = {
        "seed": seed,
        "template_intent": template["intent"],
        "coherence_strategy": "template + palette define the initial spine; optional modifiers, must overlap the active tag set, and reinforce later choices only when present",
        "modifiers_inclusion_chance": MODIFIERS_INCLUSION_CHANCE,
        "compatibility_tags": sorted(modifier_allow),
        "coherence_tags": coherence_tags,
        "avoid_tags": sorted(avoid),
        "palette_family": palette_family(palette),
        "palette_rule": palette.get("rule", "static"),
        "palette_prompt": f"{palette_prompt}; {text(accent)}",
        "typography_prompt": text(typography),
        "layout_prompt": text(layout),
        "surface_prompt": text(surface),
        "motif_prompt": text(motif),
        "interaction_prompt": text(interaction),
        "composition_rules": [text(rule) for rule in composition_rules],
        "constraints": constraints,
        "modifiers": modifiers,
        "variation_index": rng.randint(1000, 9999),
    }
    print(json.dumps(context, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
