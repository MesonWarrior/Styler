# Threaded Ledger

A dense archival interface style where warm paper surfaces are cross-checked by electric annotation marks and woven thread dividers.

## User Preferences And Assumptions

- Explicit request: create a random website visual style.
- Assumed domain: research, archival review, compliance notes, or knowledge operations dashboards.
- Assumed audience: professional users who scan records, compare status, and act repeatedly.
- Assumed tone: calm, precise, quietly tactile, with a few sharp annotation moments.
- Constraints: no existing brand cues provided; the style avoids generic blue/purple SaaS gradients and large decorative whitespace.

## Random Seed And Context

- Seed: `1776992270839-45389-73cbb512-7d77-4de9-a6bf-44348d3fe037-27cd06343ea2ca75`
- Variation index: `1941`
- Palette prompt: muted archival paper with electric annotations.
- Typography prompt: compact grotesk, high x-height, restrained weight contrast.
- Layout prompt: split workbench layout with persistent context column.
- Motif prompt: woven thread-like separators.
- Interaction prompt: snappy focus rings with visible offset.
- Constraints: make secondary actions visually quiet; include one deliberately unexpected accent shape; prefer real interface density over decorative whitespace.

## Design Principles

- Paper first, signal second: most UI surfaces should feel like marked archival stock, while electric accents appear only for focus, active filters, and important annotations.
- Dense but readable: use compact type, tight vertical rhythm, and clearly bounded rows instead of roomy marketing spacing.
- Persistent context: primary screens should keep a left or right context column visible on desktop for filters, provenance, or record metadata.
- Woven structure: separators use double rules, tiny cross ticks, or subtle thread patterns to imply stitched records and connected evidence.
- Offset attention: focus and active states should sit slightly outside components, creating a visible electric outline without changing layout.
- Unexpected accent shape: use a clipped corner lozenge or skewed tag sparingly for priority states and key metrics.

## Color System

| Name | Hex | Role | Contrast Notes |
| --- | --- | --- | --- |
| Ledger Paper | `#eee7d8` | Page background | Warm base; pair with Ink Black or Archive Umber. |
| File Stock | `#f8f2e7` | Main panels and inputs | Soft surface with enough separation from background. |
| Pressed Fiber | `#d8cdb8` | Borders, quiet dividers, disabled controls | Use for low-emphasis structure. |
| Archive Umber | `#5f503d` | Secondary text, metadata | Good on File Stock for labels and supporting copy. |
| Ink Black | `#1d1a16` | Primary text | Primary readable text color. |
| Electric Cyan | `#00aeca` | Focus rings, active filters, links | Use in small amounts; strong contrast with Ink Black nearby. |
| Signal Vermilion | `#d84a2b` | Warnings, urgent annotations | Reserve for errors, overdue items, and tiny flags. |
| Ledger Green | `#4f7f55` | Success, verified status | Muted enough for the archival palette. |
| Violet Carbon | `#50415f` | Rare secondary accent | Use for selected context groups or graph markers. |
| Chalk Blue | `#d9eef0` | Electric tint backgrounds | Use behind annotation badges, never as a page wash. |

## Typography

- Primary font: `Arial Narrow`, `Roboto Condensed`, `Arial`, `Helvetica Neue`, sans-serif.
- Fallback stack: `system-ui`, `-apple-system`, `BlinkMacSystemFont`, `Segoe UI`, sans-serif.
- Numerals and codes: `ui-monospace`, `SFMono-Regular`, `Menlo`, `Consolas`, monospace.
- Attitude: compact grotesk with high x-height; text should feel operational, not editorial.
- Weights: 400 for body, 600 for section labels and buttons, 700 only for key figures.
- Scale:
  - Page title: 30px / 1.0, weight 700.
  - Section title: 18px / 1.15, weight 700.
  - Body: 14px / 1.45, weight 400.
  - Metadata: 12px / 1.35, uppercase optional with 0.06em letter spacing.
  - Dense table text: 13px / 1.35.

## Layout And Surface Treatment

- Use a split workbench: context column at 280-340px and primary workspace filling the remaining width.
- On mobile, stack context below the toolbar and above the record list, with no horizontal overflow.
- Spacing tokens should favor density: 6, 10, 14, 18, 24, 32.
- Radius: 3px for controls, 6px for panels, 999px only for small status pills.
- Borders: 1px solid Pressed Fiber; important separators can use double-line thread patterns.
- Shadows: avoid soft floating shadows. Prefer inset hairlines and tiny offset shadows like `2px 2px 0 rgba(95,80,61,.18)`.
- Imagery: use scanned-paper textures, crop marks, ruled ledgers, and annotated document fragments. Avoid glossy product screenshots.
- Icons: simple line icons with squared terminals; keep icon stroke at 1.5-2px.
- Motion: quick 120-160ms transitions for focus, selected rows, and toolbar actions. Avoid sweeping page motion.

## Component Guidance

- Buttons: primary buttons use Ink Black with File Stock text and a 2px Electric Cyan offset on hover/focus. Secondary buttons are quiet paper buttons with umber text and fiber borders.
- Navigation: compact toolbar with grouped tabs, a visible active underline, and a small status cluster. Avoid tall nav bars.
- Cards and panels: panels should be bounded work areas with titles, metadata, and dense controls. Do not use oversized marketing cards.
- Forms: inputs use File Stock backgrounds, square-ish corners, and offset cyan focus rings. Labels should sit above controls in small uppercase text.
- Tables and lists: rows should have stable heights, thin dividers, status pills, and right-aligned metadata. Hover may tint rows with Chalk Blue.
- Alerts: use left-edge bars and clipped accent tabs. Vermilion is for risk; green is for verified; cyan is for neutral active review.
- Hero or primary screen: first screen should be the working interface itself: filters, record rows, provenance notes, and actions visible immediately.

## Accessibility Notes

- Keep Electric Cyan for outlines and accents, not body text on light backgrounds.
- Do not encode status by color alone; include labels such as `Verified`, `Conflict`, and `Needs review`.
- Focus rings must be visible and offset at least 2px from the component border.
- Preserve table/list row height at 44px minimum for pointer accuracy.
- Use Ink Black for body copy on File Stock or Ledger Paper.

## CSS Tokens

```css
:root {
  --paper: #eee7d8;
  --stock: #f8f2e7;
  --fiber: #d8cdb8;
  --umber: #5f503d;
  --ink: #1d1a16;
  --cyan: #00aeca;
  --vermilion: #d84a2b;
  --green: #4f7f55;
  --violet: #50415f;
  --chalk-blue: #d9eef0;

  --font-ui: "Arial Narrow", "Roboto Condensed", Arial, "Helvetica Neue", system-ui, sans-serif;
  --font-mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;

  --space-1: 6px;
  --space-2: 10px;
  --space-3: 14px;
  --space-4: 18px;
  --space-5: 24px;
  --space-6: 32px;

  --radius-control: 3px;
  --radius-panel: 6px;
  --shadow-offset: 2px 2px 0 rgba(95, 80, 61, 0.18);
  --border-fiber: 1px solid var(--fiber);
  --focus-ring: 0 0 0 2px var(--stock), 0 0 0 5px var(--cyan);
}
```

## HTML Preview Notes

`style.html` demonstrates a document review workbench with a persistent context column, compact toolbar, search and filters, dense record rows, alert states, quiet secondary actions, offset cyan focus states, and woven thread separators. The clipped priority marker is the deliberately unexpected accent shape from the random context.
