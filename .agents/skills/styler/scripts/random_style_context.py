#!/usr/bin/env python3
import json
import os
import random
import secrets
import time
import uuid


PALETTES = [
    "mineral neutrals with one acidic accent",
    "ink, fog, and oxidized copper",
    "warm grayscale with botanical interruption",
    "porcelain surfaces with saturated utility colors",
    "charcoal, signal white, and soft safety colors",
    "muted archival paper with electric annotations",
    "deep green-black with pale instrumentation",
    "cool concrete with coral and brass accents",
    "near-monochrome with a single vivid progress color",
    "sun-faded editorial colors with crisp dark UI chrome",
]

TYPOGRAPHY = [
    "compact grotesk, high x-height, restrained weight contrast",
    "humanist sans for UI plus measured serif for emphasis",
    "technical mono used sparingly for labels and data",
    "editorial serif headlines paired with utilitarian controls",
    "rounded sans used only where friendliness helps comprehension",
    "condensed display moments balanced by calm body text",
    "plain system stack with deliberate tracking and hierarchy",
    "industrial numerals with soft body typography",
]

GEOMETRY = [
    "asymmetric 12-column grid with anchored side rail",
    "dense dashboard grid with calm gutters",
    "large editorial blocks interrupted by precise controls",
    "modular panels with thin dividers instead of heavy cards",
    "stepped vertical rhythm inspired by printed forms",
    "full-width bands with compact interactive islands",
    "split workbench layout with persistent context column",
    "stacked mobile-first sections that become instrument panels",
]

MOTIFS = [
    "topographic contour lines",
    "registration marks and crop ticks",
    "subtle blueprint measurement rules",
    "woven thread-like separators",
    "map pins and route fragments",
    "receipt tape and ledger rows",
    "status LEDs and hardware labels",
    "museum placards and accession numbers",
    "weather chart isobars",
    "folded-paper shadows without skeuomorphism",
]

INTERACTIONS = [
    "snappy focus rings with visible offset",
    "soft pressed states and no bouncy motion",
    "progressive reveal using height and opacity",
    "hover states that change border weight before color",
    "segmented controls with clear active affordance",
    "micro-motion under 180ms with reduced-motion fallback",
    "data-first states: idle, warning, success, blocked",
    "tactile toggles and sliders with explicit labels",
]

CONSTRAINTS = [
    "avoid centered hero symmetry",
    "avoid glassmorphism",
    "avoid purple-blue gradients",
    "avoid rounded pill overload",
    "use borders before shadows",
    "make secondary actions visually quiet",
    "make empty states feel operational, not cute",
    "reserve bright color for state or action only",
    "prefer real interface density over decorative whitespace",
    "include one deliberately unexpected accent shape",
]


def pick_many(values, count):
    return random.sample(values, k=count)


def main():
    seed = f"{int(time.time() * 1000)}-{os.getpid()}-{uuid.uuid4()}-{secrets.token_hex(8)}"
    random.seed(seed)
    context = {
        "seed": seed,
        "palette_prompt": random.choice(PALETTES),
        "typography_prompt": random.choice(TYPOGRAPHY),
        "layout_prompt": random.choice(GEOMETRY),
        "motif_prompt": random.choice(MOTIFS),
        "interaction_prompt": random.choice(INTERACTIONS),
        "constraints": pick_many(CONSTRAINTS, 3),
        "variation_index": random.randint(1000, 9999),
    }
    print(json.dumps(context, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
