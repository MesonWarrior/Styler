# Contact Sheet Paper

A calm editorial product style for analytical web tools, built around paper-like canvas space, precise typographic hierarchy, and contact-sheet previews with batch markers.

## User Preferences And Assumptions

- Request: create a random visual style using the local `styler` skill.
- Assumed audience: builders and operators using a visualizer, analytics console, or dataset review tool.
- Assumed domain: a web application for inspecting visual runs, batches, events, or model outputs.
- Tone: premium, quiet, content-forward, practical, and clear.
- Constraints: no external assets or fonts in the preview; avoid generic SaaS gradients, neon, heavy shadows, and decorative large color fields.
- Accessibility: maintain strong text contrast, avoid tiny low-contrast metadata, support reduced motion, and keep interactive controls large enough for touch.

## Random Seed And Context Used

- Seed: `1776995936480-51055-01a4dcbe-b0a6-431b-9734-125cf2cd3369-b974417b9f497b6c3c727e2e`
- Variation index: `6347`
- Style template: editorial product
- Template intent: content-forward digital product with strong composition
- Compatibility tags: analog, archive, clear, editorial, expressive, neutral, paper, premium, quiet, spacious, warm
- Avoid tags: dense, hardware, industrial, neon
- Palette prompt: canvas, deep navy text, tobacco linework, and small carmine warnings; use colored surfaces only for transient states, never as decorative background fields
- Typography prompt: plain system stack with deliberate scale, tabular figures, and no decorative display face
- Layout prompt: mobile-first stacked controls that expand into instrument panels on desktop
- Surface prompt: flat editorial surfaces with typographic contrast carrying most hierarchy
- Motif prompt: thumbnail contact sheets with strong captions and batch markers
- Interaction prompt: progressive reveal uses height and opacity under 180ms with reduced-motion fallback
- Composition rules: one recurring element may have an unexpected silhouette; no cards inside cards; prefer borders and spacing over heavy shadows
- Constraints: avoid bright color covering large surfaces; avoid tiny low-contrast metadata; avoid one-note beige, slate, or purple palettes

## Design Principles

1. Editorial hierarchy over decoration: large, confident labels and disciplined spacing do most of the work.
2. Paper canvas, ink structure: backgrounds stay close to canvas and off-white; borders use tobacco and graphite rather than saturated color.
3. Carmine is operational, not decorative: red appears only for warnings, destructive states, and tiny status marks.
4. Contact sheets as system language: grids of thumbnails, captions, frame numbers, and batch flags become the main visual motif.
5. Mobile-first instruments: controls stack clearly on narrow screens, then expand into a dashboard with left rail, main review area, and right detail panel.
6. Flat premium surfaces: panels are separated by borders and rhythm, with very light shadows only where a floating affordance needs focus.
7. Motion is brisk and optional: progressive details reveal with height and opacity in under 180ms, with reduced-motion fallback.

## Color System

| Name | Hex | Role | Contrast Notes |
| --- | --- | --- | --- |
| Canvas | `#F7F3EA` | Page background and main workspace | Warm paper base; avoid using other large color fields. |
| Sheet | `#FFFDF7` | Panels, controls, thumbnail mats | High contrast against ink text. |
| Ink Navy | `#142033` | Primary text, icons, selected controls | Strong contrast on Canvas and Sheet. |
| Graphite | `#475163` | Secondary text and quiet UI labels | Use at 14px+ or with medium weight. |
| Faint Rule | `#DDD2BF` | Dividers, table rules, input borders | Pair with spacing; do not rely on it alone for state. |
| Tobacco | `#8B643F` | Linework, focus accents, batch markers | Warm structural accent; safe for borders and small marks. |
| Carmine | `#B43435` | Warnings, errors, destructive chips | Use sparingly and never as a broad background. |
| Olive Check | `#5D6B45` | Success, verified states | Muted, non-neon confirmation. |
| Blue Stamp | `#355C7D` | Informational stamps and selected metadata | Small, cool counterpoint to tobacco. |
| Amber Wash | `#F4D79B` | Temporary highlight and hover wash | Use as low-opacity or small transient state. |

## Typography

- Primary stack: `Inter`, `-apple-system`, `BlinkMacSystemFont`, `Segoe UI`, `Roboto`, `Arial`, sans-serif. The preview uses the system stack only.
- Numeric stack: same stack with `font-variant-numeric: tabular-nums`.
- Display is not decorative: headings use weight, size, and spacing, not a special face.
- Scale:
  - Page title: 40px desktop / 30px mobile, line-height 1.02, weight 720.
  - Section title: 22px, line-height 1.15, weight 700.
  - Panel heading: 16px, line-height 1.25, weight 700, uppercase avoided unless tiny labels.
  - Body: 15px, line-height 1.55, weight 450.
  - Metadata: 12px-13px, line-height 1.35, weight 650, letter spacing 0.
- Use tabular figures for timestamps, counts, percentages, run IDs, and table values.

## Layout And Spacing

- Grid: mobile single column; desktop uses a 240px navigation rail, flexible main review column, and 320px inspector panel.
- Max content width: 1440px; main canvas fills the viewport with 20px mobile padding and 28px desktop padding.
- Spacing tokens: 4, 8, 12, 16, 24, 32, 48.
- Panels are not nested inside cards. Use full-height columns, bordered rows, grouped bands, or individual repeated thumbnails.
- Radius: 4px for controls, 6px for panels, 999px only for small status pills.
- Borders: 1px solid Faint Rule; selected/focused states use Tobacco at 2px.
- Shadows: avoid by default; allowed shadow is `0 12px 28px rgba(20, 32, 51, 0.08)` for popovers or active inspector only.
- Unexpected silhouette: batch markers use a clipped ticket shape on the top-left of repeated contact-sheet items.

## Imagery, Icons, And Motifs

- Imagery should feel like inspection material: thumbnails, frame strips, data tiles, snapshots, scans, or run previews.
- Contact-sheet thumbnails use a pale mat, dark caption bar, frame numbers, and compact status marks.
- Icons should be simple line icons in Ink Navy or Graphite; use Tobacco only for active tools.
- Motif: a repeating contact-sheet grid with ticket-like batch markers and strong captions.

## Motion And Interaction

- Hover: border shifts from Faint Rule to Tobacco; background may get a small Amber Wash tint.
- Focus: 2px Tobacco outline with 2px offset.
- Active/selected: Ink Navy fill with Sheet text, or Tobacco border on Sheet for quieter choices.
- Progressive reveal: animate `max-height` and `opacity` for 140-180ms ease-out.
- Reduced motion: remove transitions and reveal content immediately.

## Component Guidance

### Buttons

- Primary buttons are Ink Navy filled with Sheet text and a thin Ink Navy border.
- Secondary buttons are Sheet filled with Ink Navy text and Tobacco border on hover.
- Destructive buttons use Carmine text/border; filled Carmine only for final confirmation.
- Use compact icon buttons for repeated tools; text buttons only for clear commands.

### Navigation

- Navigation should feel like an index, not a marketing navbar.
- Use grouped sections, active left border in Tobacco, and tabular counts.
- On mobile, collapse navigation into a top toolbar with segmented filters.

### Cards And Panels

- Use panels for major app regions; use repeated contact-sheet items for previews.
- No cards inside cards. A thumbnail can contain an image area and caption because it is the repeated object, not a nested panel.
- Captions should be strong and useful: run ID, batch, status, delta, or timestamp.

### Forms

- Inputs are Sheet with 1px Faint Rule borders, 4px radius, 44px minimum height.
- Labels sit above inputs in Graphite, 13px, weight 650.
- Selects and segmented controls use the same border language as buttons.
- Error helper text uses Carmine and should remain concise.

### Tables And Lists

- Prefer editorial row lists with strong first columns and tabular numeric columns.
- Use borders and spacing instead of zebra striping.
- Status chips should stay small and muted; Carmine only for warnings or failures.

### Alerts And Status

- Alerts appear as bordered bands, not large colored blocks.
- Warning: Sheet background, Carmine left rule, Ink Navy title, Carmine status mark.
- Success: Sheet background, Olive Check left rule.
- Info: Sheet background, Blue Stamp left rule.

### Hero Or Primary Screen

- For apps, the first screen is the usable workspace: toolbar, filters, main contact sheet, inspector, and status band.
- If adapted to a landing page, the hero should show the actual product interface or a realistic data review scene, not abstract gradients.

## Accessibility Notes

- Ink Navy on Canvas and Sheet exceeds normal text contrast expectations.
- Avoid metadata below 12px and avoid Graphite for essential data below 14px.
- Never communicate warning solely through Carmine; pair it with text, icon, or rule placement.
- Hit targets should be at least 40px high, ideally 44px for form controls.
- Respect `prefers-reduced-motion: reduce` by removing reveal animations.
- Keep focus outlines visible and offset from component borders.

## CSS Tokens

```css
:root {
  --color-canvas: #f7f3ea;
  --color-sheet: #fffdf7;
  --color-ink: #142033;
  --color-graphite: #475163;
  --color-rule: #ddd2bf;
  --color-tobacco: #8b643f;
  --color-carmine: #b43435;
  --color-olive: #5d6b45;
  --color-stamp: #355c7d;
  --color-amber: #f4d79b;

  --font-sans: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
  --font-mono-numeric: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;

  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 24px;
  --space-6: 32px;
  --space-7: 48px;

  --radius-control: 4px;
  --radius-panel: 6px;
  --radius-pill: 999px;

  --border-subtle: 1px solid var(--color-rule);
  --border-active: 2px solid var(--color-tobacco);
  --shadow-float: 0 12px 28px rgba(20, 32, 51, 0.08);

  --duration-fast: 160ms;
  --ease-standard: cubic-bezier(0.2, 0, 0.1, 1);
}
```

## HTML Preview Notes

`style.html` demonstrates a first-screen visualizer workspace with a left index rail, top operational toolbar, contact-sheet preview grid, status band, filter form controls, compact table rows, alerts, and a right inspector panel. The preview embeds all CSS and uses only local HTML/CSS/SVG-like gradient patterns, so it opens directly in a browser without a build step.
