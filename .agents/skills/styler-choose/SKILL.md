---
name: styler-choose
description: Generate a chooser gallery before committing to a full visual style.  Use only if the user specifically requests this skill.
---

# Styler Choose

Use this skill to create a temporary selection surface for visual style exploration. The workflow is two-stage: first generate 20 small style samples, then wait for the user to choose one before producing the complete style.

## Workflow

1. Ensure `.styler/` exists in the current project.
2. Run the existing random style context generator 20 times:

   ```bash
   python3 -B .agents/skills/styler/scripts/random_style_context.py
   ```

3. Synthesize each random context into a distinct mini style direction. Preserve each sample's style.
4. Write exactly one chooser file: `.styler/styler-choose.html`.
5. If `.styler/styler-choose.html` already exists, overwrite it completely. Do not create dated, numbered, backup, or additional chooser HTML files.
6. Tell the user the chooser file path and ask them to pick a sample by number or name.
7. When the user chooses a sample, create a complete style from that selected sample under `.styler/<style-name>/style.md` and `.styler/<style-name>/style.html`, following the `styler` skill's quality bar and output requirements.

## Chooser HTML Requirements

The chooser file must be standalone and open directly in a browser. It should contain a grid of 20 rectangular samples.

Each sample is a miniature web page, not a decorative mood tile. The structure is strict:

- Each style gets one rectangular sample viewport.
- It's normal for the corners of the samples to be rounded. Don't remove it.
- The sample viewport background represents that style's page background.
- Centered inside that viewport is exactly one standard panel that would plausibly appear on a real web page using that style.
- Centered inside the panel is exactly one button.
- The button contains text.
- The visual sample must not include additional decorative geometry, abstract shapes, motifs, mock charts, faux diagrams, extra UI widgets, or pseudo-element ornaments unless the selected style context explicitly requires that exact language for real product UI.
- Variation should come from realistic page background, panel surface, border language, radius, typography, contrast, and button treatment.

Each sample must also include:

- A visible number from 01 to 20.
- A short memorable style name.

Use `.styler/templates/styler-choose.html` as a template. Use the sample format provided there.

## Guardrails

- The chooser is disposable and must always be overwritten at `.styler/styler-choose.html` on repeated use.
- Do not clutter `.styler/` with multiple chooser galleries.
- Keep chooser samples primitive; save detailed implementation effort for the user's chosen sample.
- Please don't make a square pattern on the background of the body and other elements.
- Do not use CSS pseudo-elements to add visual content inside samples. Use them only for nonvisual helpers if absolutely necessary.
- Do not style the sample viewport itself as a card or panel. It is the page background for that style.
