---
name: styler-choose
description: Generate a chooser gallery before committing to a full visual style. Use only if the user specifically requests this exact skill. Do not use it at your own discretion without the user's permission.
---

# Styler Choose

Use this skill to create a temporary selection surface for visual style exploration. The workflow is two-stage: first generate 20 small style samples, then wait for the user to choose one before producing the complete style.

## Workflow

1. Ensure `.styler/` exists in the current project.
2. Run the existing random style context generator 20 times:

   ```bash
   python3 -B .agents/skills/styler/scripts/random_style_context.py
   ```

3. Synthesize each random context into a distinct mini style direction. Preserve each sample's style, but treat generated palette language as editable when colors do not harmonize.
4. Write exactly one chooser file: `.styler/styler-choose.html`.
5. If `.styler/styler-choose.html` already exists, overwrite it completely. Do not create dated, numbered, backup, or additional chooser HTML files.
6. Tell the user the chooser file path and ask them to pick a sample by number or name.
7. When the user chooses a sample, create a complete style from that selected sample under `.styler/<style-name>/style.md` and `.styler/<style-name>/style.html`, following the `styler` skill's quality bar and output requirements.

## Color Harmony Review

Before writing the chooser, review every sample palette through practical color theory: hue relationship, temperature, saturation, value contrast, accent load, and whether the palette reads as analogous, complementary, split-complementary, triadic, or intentionally neutral.

If a random palette produces clashing, muddy, or accidental combinations, you may adjust hue, saturation, lightness, or role assignment while preserving the sample's concept. The visible swatches and the miniature page must use the corrected palette, not the uncorrected random phrase. Keep explicit user-required or brand colors when present, and tune the surrounding colors around them.

## Chooser HTML Requirements

The chooser file must be standalone and open directly in a browser. It should contain a grid of 20 rectangular samples.

Each sample is a miniature web page, not a decorative mood tile. The structure is strict:

- Each style gets one rectangular sample viewport.
- It's normal for the corners of the samples to be rounded. Don't remove it.
- Above each sample viewport, show the style's core palette as 4-6 small color swatches. These palette swatches are metadata for comparison, not decorative shapes inside the sample viewport.
- The sample viewport background represents that style's page background.
- At the top of the sample viewport, include a small pseudo-navbar with short text. It is required as a style sample even when the final site may not use a top navbar.
- Below the pseudo-navbar, center exactly one standard panel that would plausibly appear on a real web page using that style.
- Inside the panel, include one short, real-size text line above exactly one centered button. The text line is required to show how body or helper text behaves on a panel.
- The button contains text.
- The visual sample must not include additional decorative geometry, abstract shapes, motifs, mock charts, faux diagrams, extra UI widgets, or pseudo-element ornaments unless the selected style context explicitly requires that exact language for real product UI.
- Variation should come from realistic page background, palette, pseudo-navbar treatment, panel surface, border language, radius, typography, contrast, panel text, and button treatment.

Each sample must also include:

- A visible number from 01 to 20.
- A short memorable style name.

Use `./templates/styler-choose.html` as a template. Use the sample format provided there.

## Guardrails

- The chooser is disposable and must always be overwritten at `.styler/styler-choose.html` on repeated use.
- Do not clutter `.styler/` with multiple chooser galleries.
- Do not keep a sample palette just because the generator produced it; correct color-theory conflicts before the user sees the chooser.
- Keep chooser samples primitive; save detailed implementation effort for the user's chosen sample.
- Please don't make a square pattern on the background of the body and other elements.
- Do not use CSS pseudo-elements to add visual content inside samples. Use them only for nonvisual helpers if absolutely necessary.
- Do not style the sample viewport itself as a card or panel. It is the page background for that style.
