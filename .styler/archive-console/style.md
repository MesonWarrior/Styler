# Archive Console

Archive Console is a compact, instrument-like web style that treats product screens like curated control rooms: dark, precise, labeled, and quietly tactile.

## User Preferences And Assumptions

- Request: create a random visual style.
- Assumption: the style should work for a modern web app, internal tool, dashboard, or product interface.
- Assumption: no existing brand colors, logo, accessibility constraints, or disliked styles were provided.
- Constraint: the preview is standalone and uses no external fonts, CDNs, build steps, or remote images.

## Random Seed And Context

- Seed: `1776991922870-44609-6ca414e6-60cc-4400-93af-3dc64947fe57-78002577bce69e9b`
- Variation index: `5879`
- Palette prompt: deep green-black with pale instrumentation
- Typography prompt: condensed display moments balanced by calm body text
- Layout prompt: full-width bands with compact interactive islands
- Motif prompt: museum placards and accession numbers
- Interaction prompt: tactile toggles and sliders with explicit labels
- Constraints: use borders before shadows; reserve bright color for state or action only; include one deliberately unexpected accent shape

## Design Principles

- Curated utility: every section should feel labeled, catalogued, and intentionally placed, like an exhibit case for live operational data.
- Pale instrumentation: use off-white, mint-gray, and muted brass lines against a deep green-black field for quiet legibility.
- Compact islands: primary controls sit in dense, bounded modules inside wider horizontal bands.
- Accession logic: metadata labels, serial IDs, timestamps, and small numbered tags become part of the visual language.
- Borders first: depth comes from strokes, insets, and layered outlines before soft shadows.
- Bright action discipline: high-chroma lime is reserved for primary action, selected state, progress, and critical live indicators.
- Unexpected accent: use a slanted lime ticket shape as a recurring highlight behind one key status or count.

## Color System

| Token | Hex | Role | Contrast Notes |
| --- | --- | --- | --- |
| Ink Vault | `#07110e` | Page background | Base surface, high contrast with pale text |
| Green Glass | `#0d1c18` | Section bands, panels | Slight lift from background |
| Case Liner | `#142a24` | Raised islands, inputs | Use with borders for separation |
| Porcelain Readout | `#eef4df` | Primary text | Strong contrast on dark surfaces |
| Fog Label | `#a9b9a8` | Secondary text, labels | Use at normal weight, avoid tiny sizes |
| Aged Brass | `#b8a46e` | Borders, dividers, metadata | Muted enough for frequent use |
| Active Lime | `#d8ff52` | Primary action, live state | Bright color, use sparingly |
| Signal Cyan | `#8ad7cf` | Informational state | Secondary state color |
| Clay Warning | `#d9895b` | Warning state | Warm status without becoming dominant |
| Deep Red | `#a94d4d` | Error state | Pair with Porcelain Readout for text |

## Typography

- Display: `Arial Narrow`, `Roboto Condensed`, `Aptos Narrow`, `Helvetica Neue Condensed`, `Arial`, sans-serif.
- Body: `Inter`, `Aptos`, `Segoe UI`, `Helvetica Neue`, `Arial`, sans-serif.
- Mono/data: `SFMono-Regular`, `Consolas`, `Liberation Mono`, monospace.
- Scale: 12 metadata, 14 labels and dense UI, 16 body, 20 panel titles, 28 section headings, 44 primary display.
- Weight: body 400 to 500; labels 650; display 700 to 800.
- Letter spacing: keep normal for body; use `0.04em` only for tiny uppercase metadata.

## Layout And Surface

- Use full-width bands with constrained inner content at `min(1180px, calc(100vw - 32px))`.
- Compose screens as a primary work area plus compact side islands.
- Use 8px radius for panels and controls; 999px only for small pills, toggles, and accession tags.
- Spacing scale: 4, 8, 12, 16, 24, 32, 48.
- Borders: default `1px solid rgba(184, 164, 110, 0.34)`.
- Shadows: subtle only, such as `0 18px 60px rgba(0,0,0,.28)` on overlays or dominant panels.
- Imagery: prefer inline diagrams, ruled grids, abstract instrument marks, and catalog labels over stock imagery.
- Icons: thin-line icons, status dots, chevrons, sliders, and numbered badges.
- Motion: 120 to 180ms, tactile, small translations only. Avoid large sweeping transitions.

## Component Guidance

- Buttons: primary buttons use Active Lime with Ink Vault text; secondary buttons are dark with brass borders; destructive buttons use Deep Red fill only when confirmed.
- Navigation: compact top toolbar with product name, small accession ID, segmented nav, and one bright action.
- Cards and panels: use catalog labels, serial numbers, and visible borders. Avoid card stacks inside cards.
- Forms: dark fields with brass borders, explicit labels, helper text in Fog Label, focus ring in Active Lime.
- Tables and lists: dense rows, monospaced IDs, status dots, and right-aligned numeric columns.
- Alerts: use tinted dark backgrounds, strong left border, and one clear status word.
- Hero or primary screen: should be the actual work surface, not a marketing hero. Lead with a large operational readout and controls.

## Accessibility Notes

- Keep body text at 16px or larger where content is explanatory.
- Do not use color alone for status; pair status dots with labels.
- Ensure the bright lime accent appears on large controls or with dark text for contrast.
- Maintain visible focus outlines on all interactive elements.
- Avoid dense uppercase copy longer than short metadata labels.

## CSS Tokens

```css
:root {
  --ink-vault: #07110e;
  --green-glass: #0d1c18;
  --case-liner: #142a24;
  --porcelain-readout: #eef4df;
  --fog-label: #a9b9a8;
  --aged-brass: #b8a46e;
  --active-lime: #d8ff52;
  --signal-cyan: #8ad7cf;
  --clay-warning: #d9895b;
  --deep-red: #a94d4d;
  --border-soft: rgba(184, 164, 110, 0.34);
  --border-strong: rgba(184, 164, 110, 0.62);
  --shadow-panel: 0 18px 60px rgba(0, 0, 0, 0.28);
  --radius-panel: 8px;
  --radius-pill: 999px;
  --font-display: "Arial Narrow", "Roboto Condensed", "Aptos Narrow", "Helvetica Neue Condensed", Arial, sans-serif;
  --font-body: Inter, Aptos, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
  --font-mono: SFMono-Regular, Consolas, "Liberation Mono", monospace;
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 24px;
  --space-6: 32px;
  --space-7: 48px;
  --motion-fast: 140ms ease;
}
```

## HTML Preview Notes

`style.html` demonstrates a first-screen archive operations console with a compact toolbar, primary readout, accession-number metadata, tactile toggles and sliders, form controls, status alerts, a dense collection table, and the slanted lime ticket accent shape.
