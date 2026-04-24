---
name: styler-choose
description: Generate a chooser gallery before committing to a full visual style.  Use only if the user specifically requests this skill.
---

# Styler Choose

Use this skill to create a temporary selection surface for visual style exploration. The workflow is two-stage: first generate 18 small style samples, then wait for the user to choose one before producing the complete style.

## Workflow

1. Ensure `.styler/` exists in the current project.
2. Run the existing random style context generator 18 times:

   ```bash
   python3 -B .agents/skills/styler/scripts/random_style_context.py
   ```

3. Synthesize each random context into a distinct mini style direction. Preserve each sample's style.
4. Write exactly one chooser file: `.styler/styler-choose.html`.
5. If `.styler/styler-choose.html` already exists, overwrite it completely. Do not create dated, numbered, backup, or additional chooser HTML files.
6. Tell the user the chooser file path and ask them to pick a sample by number or name.
7. When the user chooses a sample, create a complete style from that selected sample under `.styler/<style-name>/style.md` and `.styler/<style-name>/style.html`, following the `styler` skill's quality bar and output requirements.

## Chooser HTML Requirements

The chooser file must be standalone and open directly in a browser. It should contain a grid of 18 rectangular samples arranged as 6 columns by 3 rows on desktop, with responsive wrapping on smaller screens.

Each sample is a miniature web page, not a decorative mood tile. The structure is strict:

- Each style gets one rectangular sample viewport.
- The sample viewport background represents that style's page background.
- Centered inside that viewport is exactly one standard panel that would plausibly appear on a real web page using that style.
- Centered inside the panel is exactly one button.
- The button contains text.
- The visual sample must not include additional decorative geometry, abstract shapes, motifs, mock charts, faux diagrams, extra UI widgets, or pseudo-element ornaments unless the selected style context explicitly requires that exact language for real product UI.
- Variation should come from realistic page background, panel surface, border language, radius, typography, contrast, and button treatment.

Each sample must also include:

- A visible number from 01 to 18.
- A short memorable style name.

Place the number and name as a small neutral selection label that does not become part of the miniature page design. The label must not add another panel, badge, pill, geometric shape, or decorative layer.

Recommended DOM shape per sample:

```html
<article class="sample sample-01" aria-label="01 Style Name">
  <span class="sample-label">01 Style Name</span>
  <div class="panel">
    <button>Button text</button>
  </div>
</article>
```

The `.sample` is the page viewport, `.panel` is the only panel element, and `button` is the only control inside the panel.

## Guardrails

- The chooser is disposable and must always be overwritten at `.styler/styler-choose.html` on repeated use.
- Do not clutter `.styler/` with multiple chooser galleries.
- Keep chooser samples primitive; save detailed implementation effort for the user's chosen sample.
- Please don't make a square pattern on the background of the body and other elements.
- Do not use CSS pseudo-elements to add visual content inside samples. Use them only for nonvisual helpers if absolutely necessary.
- Do not style the sample viewport itself as a card or panel. It is the page background for that style.
