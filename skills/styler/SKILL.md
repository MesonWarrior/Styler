---
name: styler
description: Generate a complete visual style direction for websites from user preference and write the result to a .styler style folder containing style.md plus a self-contained style.html preview. Use only if the user specifically requests this skill.
---

# Visual Style Generator

## Workflow

1. Gather the user's explicit preferences: audience, domain, tone, constraints, dislikes, accessibility needs, and any existing brand cues. If details are missing, make reasonable assumptions and record them in `style.md`.
2. Run `scripts/random_style_context.py` from this skill before inventing the style. Treat its output as required creative input, not decoration. If style contexts have already been generated via `/styler-choose` skill and the user has selected a specific one, then use the user-selected context instead of this step.
3. Synthesize a style that combines the user's wishes with the random context. Let user requirements win when there is conflict, but preserve at least three random-context influences. The agent may sometimes add a fitting design idea of its own when it strengthens the style, as long as it harmonizes with the random context instead of replacing it.
4. Create a URL-safe, lowercase `style-name` from the style concept, such as `quiet-signal`, `civic-neon`, or `paper-console`. If the user provided a name, normalize it.
5. Write `.styler/<style-name>/style.md` in the current project or user-specified target directory.
6. Write `.styler/<style-name>/style.html` as a standalone visualization of the style.

## Random Context

Run:

```bash
python3 .agents/skills/styler/scripts/random_style_context.py
```

Use the returned seed and fields in `style.md`. The script intentionally combines a random style template with compatible palette, typography, layout, surface, motif, interaction, composition, and constraint choices so repeated uses produce different directions without clashing.

The random context should affect real decisions:

- Palette temperature, accent behavior, and contrast rhythm.
- Typography attitude and density.
- Layout geometry, spacing, motion, and surface treatment.
- Template intent, composition rules, and compatibility/avoid tags.
- Coherence strategy, coherence tags, and optional `modifiers` such as era, reference domain, material, geometry, media, navigation, accessibility, and component signature.
- One unexpected motif or constraint that prevents default AI taste.

Do not silently ignore the random context because it feels inconvenient. If a random item conflicts with the user's preference, adapt it and explain the adaptation in `style.md`.

## style.md Requirements

Include concise, implementation-ready sections:

- Title and one-sentence concept.
- User preferences and assumptions.
- Random seed/context used.
- Design principles, including how the random context shaped the result.
- Color system with names, hex values, roles, and contrast notes.
- Typography system with font recommendations, scale, weight, and fallback stacks.
- Layout, spacing, grid, radius, shadows, borders, imagery, icons, motion, and interaction states.
- Component guidance for buttons, navigation, cards/panels, forms, tables/lists, alerts, and hero or primary screen treatment.
- Accessibility notes.
- CSS tokens in a fenced `css` block.
- HTML preview notes describing what `style.html` demonstrates.

Keep it specific enough that another agent can implement a site without re-inventing the style.

## Color Harmony Review

Before finalizing `style.md` or `style.html`, review the palette through practical color theory: hue relationship, temperature, saturation, value contrast, simultaneous accent load, and whether the chosen scheme reads as analogous, complementary, split-complementary, triadic, or intentionally neutral.

The random context palette is a starting point, not an excuse to keep colors that clash. If generated colors, user-suggested colors, or sampled accents do not work together, you may adjust hue, saturation, lightness, or role assignment until the palette feels coherent and readable. Preserve explicit brand or user-required colors where possible, and adapt surrounding support colors around them. Record meaningful color changes in `style.md` so implementers know the final palette is intentional.

## style.html Requirements

Create a self-contained HTML file that visually demonstrates the invented style. It must work by opening the file directly in a browser.

The preview should include:

- Embedded CSS tokens that match `style.md`.
- A first-screen composition, not a generic marketing essay.
- Navigation or toolbar, primary content, secondary panels/cards, buttons, form controls, list/table-like data, alert/status states, and at least one visual motif from the random context.
- Responsive behavior for mobile and desktop.
- Realistic sample content tailored to the user's domain.

Do not use external CDNs, external fonts, remote images, or build steps unless the user explicitly asks. Use CSS, inline SVG, gradients, generated patterns, or semantic layout directly in the HTML.

## Quality Bar

- Avoid one-note palettes and overused generic purple/blue SaaS gradients unless requested.
- Do not keep a color combination that feels accidental, muddy, or disharmonious; tune the colors using the Color Harmony Review before writing final tokens.
- Use stable dimensions and responsive constraints so text and controls do not overlap.
- Make the HTML preview aesthetically complete enough to judge the style at a glance.
- Keep file paths exactly under `.styler/<style-name>/`.
- After writing files, mention the generated style name and paths.
- Don't make a square pattern on the background of the body and other elements.
- Don't use SVG visuals unless they're related to charts or other standard website elements.
