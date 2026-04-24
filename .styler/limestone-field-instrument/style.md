# Limestone Field Instrument

Rugged, precise interface style for data visualizers and monitoring tools: limestone work surfaces, graphite structure, explicit operational states, and a single vermilion action accent.

## User Preferences And Assumptions

- User asked for a random style with no domain, audience, brand, or accessibility constraints specified.
- Assumed domain: a browser-based data visualizer or monitoring/control surface, based on the current project name.
- Assumed audience: technical users who scan dense data, adjust parameters, and need clear state feedback.
- Assumed tone: focused, tactile, operational, polished but not decorative.
- Existing brand cues: none provided.
- Dislikes/constraints inferred from the skill: avoid square background patterns, generic purple/blue SaaS gradients, decorative whitespace, and remote assets.

## Random Seed/Context Used

- Seed: `1776996826779-52720-d14a7487-ab50-485c-b23f-dbe6fb387b32-2b0b8ca68b25f50f3e0ca3e7`
- Template: `field instrument`
- Intent: rugged but polished tool surface for monitoring and control.
- Palette: limestone, graphite, bone, vermilion action accent, plus one vivid diagnostic spike.
- Typography: technical mono for metadata only, neutral sans for reading.
- Layout: split workbench with primary canvas, right-side inspector, and bottom status strip.
- Surface: enamel or powder-coated hardware feel, subtle beveled focus states.
- Motif: stitched or taped separators rendered as simple CSS borders.
- Interaction: explicit states: idle, selected, pending, warning, blocked, complete.
- Preserved influences: compact workbench geometry, muted hardware palette, taped separators, explicit state vocabulary, and border-first depth.

## Design Principles

- **Operational first:** every surface should help the user inspect, compare, filter, or act. Avoid hero-like empty space inside the application.
- **Tactile precision:** use borders, inset highlights, small bevels, and firm spacing instead of glassmorphism or heavy shadows.
- **Accent discipline:** vermilion is reserved for primary action and urgent selection. The diagnostic cyan appears only for live signal, progress, or measurement.
- **Stable density:** compact controls are allowed, but touch targets remain at least 40px high where interaction is primary.
- **State clarity:** every important object can carry a readable state label such as idle, selected, pending, warning, blocked, or complete.

## Color System

| Name | Hex | Role | Contrast Notes |
| --- | --- | --- | --- |
| Graphite | `#202322` | Primary text, navigation, heavy borders | High contrast on limestone and bone |
| Iron | `#3b403d` | Secondary text, icon strokes | Use for quieter labels |
| Limestone | `#d8d2c2` | App background | Warm neutral, not a card color |
| Bone | `#f3eee2` | Primary panels and forms | Use with graphite text |
| Enamel | `#ebe4d5` | Raised controls, table rows | Slightly darker than bone |
| Tape | `#b9b09d` | Dividers, stitched separators | Use dashed or double borders |
| Vermilion | `#c9442e` | Primary action, selected, destructive warning | White text passes for large/medium UI labels; prefer graphite text on pale vermilion tints |
| Diagnostic Cyan | `#00a7b5` | Live signal, telemetry spike, progress | Use sparingly against graphite or bone |
| Field Amber | `#b87916` | Warning state | Pair with pale amber fill |
| Complete Green | `#4d7b45` | Complete/healthy state | Pair with pale green fill |
| Blocked Maroon | `#7c2f2f` | Blocked/error state | Use with light fill or white text |

## Typography

- Reading/UI font: `Inter`, `Segoe UI`, `Roboto`, `Helvetica Neue`, `Arial`, sans-serif.
- Metadata font: `IBM Plex Mono`, `SFMono-Regular`, `Consolas`, `Liberation Mono`, monospace.
- Display scale: 32/38 for primary screen title, 22/28 for section heads, 16/24 body, 14/20 compact UI, 12/16 metadata.
- Weights: 650 for headings, 600 for controls, 450-500 for body, 500 for mono metadata.
- Letter spacing: keep at `0`; use uppercase sparingly for short metadata labels only.

## Layout And Surfaces

- Primary shell: full-height workbench with top toolbar, main split area, and fixed bottom status strip.
- Desktop grid: `minmax(0, 1fr) 340px` with a 12px gap; right inspector remains visually secondary.
- Mobile grid: single column, inspector below the canvas, status strip becomes wrapped rows.
- Spacing: 4px base rhythm; common gaps are 8, 12, 16, 24, and 32px.
- Radius: 3px for controls, 5px for panels. Avoid pill-shaped components unless representing a compact status chip.
- Shadows: minimal. Prefer `inset` highlights and 1px borders; use a short shadow only for active overlays.
- Borders: graphite for structural boundaries, tape for interior separators, dashed borders for taped/stitched motif.
- Imagery: use inline diagrams, signal lines, waveform bands, labels, and measurement glyphs rather than stock imagery.
- Icons: simple line icons or CSS/SVG strokes at 1.5-2px, aligned to the same grid as text.
- Motion: 120-180ms color, border, and transform transitions. Do not animate layout while data is being scanned.

## Interaction States

- Idle: bone/enamel surface, tape border, graphite text.
- Hover: slightly darker enamel fill and stronger graphite border.
- Focus: subtle beveled ring using diagnostic cyan outside and bone inset.
- Selected: vermilion left rail or top rule, never a full red wash unless urgency is high.
- Pending: amber border plus mono state label.
- Warning: amber text/border with pale amber fill.
- Blocked: maroon border, firm label, and clear next action.
- Complete: green label with pale fill.

## Component Guidance

- **Buttons:** 40px minimum height, 3px radius, clear icon or short verb. Primary uses vermilion fill with bone text; secondary uses enamel fill with graphite border.
- **Navigation/toolbar:** compact, hardware-like strip with grouped controls separated by dashed tape borders.
- **Cards/panels:** use only for individual tools, inspector blocks, or repeated data modules. No cards inside cards.
- **Forms:** labels above controls, mono helper text for units/IDs, beveled focus, and compact stacked fields in inspectors.
- **Tables/lists:** dense rows with strong first column, small mono metadata, state chips at row end, and no zebra stripes unless scan volume is high.
- **Alerts:** inline status bars with a left state rail and explicit label. Avoid vague color-only feedback.
- **Hero/primary screen:** first viewport is the actual workbench: canvas, inspector, toolbar, and status strip. No marketing hero.

## Accessibility Notes

- Maintain at least 4.5:1 contrast for body text and 3:1 for large text and UI boundaries.
- Do not rely on color alone; every state needs a text label or icon treatment.
- Keep primary interactive targets at least 40px tall, with 8px gaps when controls are adjacent.
- Respect `prefers-reduced-motion`; remove nonessential transitions.
- Use visible focus states that do not depend on box shadow alone.

## CSS Tokens

```css
:root {
  --color-graphite: #202322;
  --color-iron: #3b403d;
  --color-limestone: #d8d2c2;
  --color-bone: #f3eee2;
  --color-enamel: #ebe4d5;
  --color-tape: #b9b09d;
  --color-vermilion: #c9442e;
  --color-cyan: #00a7b5;
  --color-amber: #b87916;
  --color-green: #4d7b45;
  --color-maroon: #7c2f2f;

  --font-ui: Inter, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  --font-mono: "IBM Plex Mono", SFMono-Regular, Consolas, "Liberation Mono", monospace;

  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-6: 24px;
  --space-8: 32px;

  --radius-control: 3px;
  --radius-panel: 5px;
  --border-strong: 1px solid var(--color-graphite);
  --border-soft: 1px solid var(--color-tape);
  --border-taped: 1px dashed var(--color-tape);
  --shadow-active: 0 8px 20px rgba(32, 35, 34, 0.14);
  --focus-ring: 0 0 0 2px var(--color-bone), 0 0 0 4px var(--color-cyan);
}
```

## HTML Preview Notes

`style.html` demonstrates a first-screen visualizer workbench with compact toolbar controls, a signal canvas, a right inspector, status chips, form controls, list/table data, alert states, and taped separators. It uses no external assets or build step and avoids square background patterns.
