# Baseline Terminal

Baseline Terminal is a cool, dense market-terminal style for operational data tools where quantitative baselines, compact controls, and quiet status color make fast comparison feel trustworthy.

## User Preferences And Assumptions

- Explicit request: create a random visual style.
- Assumed domain: a transaction, event, or analytics visualizer with repeated scanning and comparison workflows.
- Assumed audience: professional operators, analysts, builders, and reviewers who need state changes to read quickly.
- Assumed tone: precise, calm, data-forward, and utilitarian rather than editorial or decorative.
- Constraints: no existing brand colors, logo, accessibility requirements, or dislikes were provided; the preview uses no external fonts, CDNs, remote images, or build steps.

## Random Seed And Context

- Seed: `1776995501592-49566-6faece22-2ad3-40eb-8058-6c5a19dc384e-492d3cc3364d31c3621dc406`
- Variation index: `4345`
- Style template: market terminal.
- Template intent: fast scanning, comparison, and state changes without visual noise.
- Palette prompt: graphite, steel blue, ceramic white, and low-saturation mint feedback; warnings and destructive actions use separate hues from the primary action color.
- Typography prompt: high x-height sans, compact captions, and display type only for true page titles.
- Layout prompt: modular panel grid with hairline dividers and strong alignment anchors.
- Surface prompt: matte panels with 1px borders, shallow shadows only for active overlays.
- Motif prompt: subtle chart baselines and reference bands behind quantitative content.
- Interaction prompt: empty states offer the next operational step, not illustration-led encouragement.
- Composition rules: cap simultaneous accent hues at two plus neutral state colors; make controls compact but keep hit targets accessible; do not put cards inside cards.
- Constraints: avoid purple-blue gradient dominance, oversized marketing hero type inside tool surfaces, and bright color covering large surfaces.

## Design Principles

- Scan before admire: hierarchy should support row comparison, status recognition, and numeric reading before expressive branding.
- Cool neutral trust: graphite and ceramic white carry most of the interface, while steel blue provides structure and low-saturation mint marks success or live sync.
- Baseline logic: charts, counters, tables, and panels use faint reference bands so the user can judge deviation without decorative graph noise.
- Dense but reachable: controls are visually compact, but button and input hit targets stay at 40px or larger.
- Borders over glow: separation comes from 1px hairlines, matte panels, and aligned grid edges; shadows appear only on popovers, modals, and active overlays.
- State color discipline: mint, amber, and red have distinct jobs. Primary action is steel blue, so warnings and destructive actions never compete with it.
- Operational empty states: a blank or missing result should suggest the next concrete action, such as `Adjust filters`, `Import batch`, or `Start replay`.

## Color System

| Token | Hex | Role | Contrast Notes |
| --- | --- | --- | --- |
| Graphite Deck | `#111417` | Page background | Main dark field with high contrast against Ceramic White. |
| Carbon Panel | `#171c20` | Primary panels, toolbar | Matte surface; use with hairline borders. |
| Slate Rail | `#242b31` | Secondary panels, table headers, inactive controls | Clear lift from Carbon Panel. |
| Steel Action | `#557a95` | Primary buttons, active tabs, selected chart line | Works with white text; use sparingly. |
| Ceramic White | `#f4f7f4` | Primary text and high-contrast UI text | Strong contrast on all dark surfaces. |
| Fog Numeric | `#aab5b4` | Secondary text, helper copy, muted numbers | Do not use below 12px. |
| Mint Confirm | `#8fc9ad` | Success, synced, positive deltas | Low saturation feedback, readable on dark tints. |
| Amber Drift | `#d0a65e` | Warnings, delayed states, threshold bands | Separate from primary action hue. |
| Red Cancel | `#c96868` | Destructive actions, errors, failed states | Pair with explicit text labels. |
| Baseline Blue | `#31475a` | Reference bands, grid lines, quiet chart fill | Background structural color, not a CTA. |
| Hairline | `rgba(244, 247, 244, 0.13)` | Borders and dividers | Default separator on dark surfaces. |

## Typography

- UI font: `Inter`, `Aptos`, `Segoe UI`, `Helvetica Neue`, `Arial`, sans-serif.
- Data font: `SFMono-Regular`, `Consolas`, `Liberation Mono`, `Menlo`, monospace.
- Attitude: high x-height, compact, practical, with no oversized display inside tool surfaces.
- Scale: 11px metadata, 12px compact labels, 13px table rows, 14px controls, 16px body, 20px panel titles, 28px page title.
- Weight: 400 for body, 500 for numeric labels, 650 for buttons and section titles, 700 only for top-level screen title or key metric.
- Letter spacing: 0 for normal text; use `0.06em` only for short uppercase metadata labels.
- Numeric guidance: use tabular numerals where possible; right-align comparable values.

## Layout, Surface, And Motion

- Use a constrained shell at `min(1280px, calc(100vw - 32px))`, with a compact top toolbar and a 12-column modular grid.
- Desktop layout: primary quantitative panel spans 7-8 columns; side status and filters occupy 4-5 columns; lists/tables use full-width rows below.
- Mobile layout: toolbar wraps into two rows, panels stack in priority order, tables become labeled row groups without horizontal overflow.
- Spacing scale: 4, 8, 12, 16, 20, 28, 40.
- Radius: 6px for panels and controls, 999px only for status pills and segmented controls.
- Borders: 1px solid Hairline for all panels, inputs, rows, and dividers.
- Shadows: none by default; active overlays may use `0 18px 48px rgba(0, 0, 0, 0.34)`.
- Imagery: use inline charts, baseline bands, reference ticks, grid marks, and sparklines. Avoid stock photos and decorative illustrations.
- Icons: thin line icons, simple arrows, filters, clocks, link marks, and status dots. Keep icon strokes from 1.5px to 2px.
- Motion: 120-180ms ease for hover, focus, row selection, and filter state. Avoid sweeping page transitions.

## Component Guidance

- Buttons: primary buttons use Steel Action with Ceramic White text; secondary buttons are dark with Hairline borders; destructive buttons use Red Cancel only for irreversible actions.
- Navigation: compact toolbar with product/workspace name, active segmented tabs, sync status, and one primary action.
- Panels: use flat matte panels with direct children only. Do not nest cards inside cards; use rows, dividers, or grid sections instead.
- Forms: labels above controls, dark inputs, 40px minimum height, focus ring in Mint Confirm, disabled state in Slate Rail with muted text.
- Tables and lists: dense rows, monospaced identifiers, right-aligned values, visible status text, and reference bands behind numeric columns when useful.
- Alerts: use a tinted panel with a left border and a short state word such as `Delayed`, `Synced`, or `Failed`.
- Hero or primary screen: the first viewport should be the actual operating surface: filters, quantitative comparison, state panels, table rows, and actions visible immediately.

## Accessibility Notes

- Do not rely on color alone for status; pair every color signal with text labels or icons.
- Maintain 40px minimum hit targets even when visual density is high.
- Use Ceramic White for primary text and avoid long paragraphs in Fog Numeric.
- Keep focus outlines visible with at least 2px contrast against the component background.
- Ensure warning and error colors are separate from Steel Action so destructive states cannot be mistaken for primary actions.
- Avoid bright accent fills across large surfaces; accents should guide attention, not reduce dark-mode readability.

## CSS Tokens

```css
:root {
  --graphite-deck: #111417;
  --carbon-panel: #171c20;
  --slate-rail: #242b31;
  --steel-action: #557a95;
  --ceramic-white: #f4f7f4;
  --fog-numeric: #aab5b4;
  --mint-confirm: #8fc9ad;
  --amber-drift: #d0a65e;
  --red-cancel: #c96868;
  --baseline-blue: #31475a;
  --hairline: rgba(244, 247, 244, 0.13);
  --hairline-strong: rgba(244, 247, 244, 0.24);

  --font-ui: Inter, Aptos, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
  --font-data: SFMono-Regular, Consolas, "Liberation Mono", Menlo, monospace;

  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 28px;
  --space-7: 40px;

  --radius-control: 6px;
  --radius-pill: 999px;
  --border-hairline: 1px solid var(--hairline);
  --shadow-overlay: 0 18px 48px rgba(0, 0, 0, 0.34);
  --focus-ring: 0 0 0 2px rgba(143, 201, 173, 0.45);
  --motion-fast: 140ms ease;
}
```

## HTML Preview Notes

`style.html` demonstrates a first-screen analytics terminal with a compact toolbar, segmented navigation, live status alert, filter form controls, baseline chart bands, metric panels, dense transaction rows, status pills, and operational empty-state language. The subtle chart baseline motif appears behind quantitative content and inside the throughput panel.
