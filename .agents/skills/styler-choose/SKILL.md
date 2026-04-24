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

3. Synthesize each random context into a distinct mini style direction. Preserve each sample's seed, palette prompt, typography prompt, layout prompt, surface prompt, motif prompt, interaction prompt, constraints, palette family, and palette rule.
4. Write exactly one chooser file: `.styler/styler-choose.html`.
5. If `.styler/styler-choose.html` already exists, overwrite it completely. Do not create dated, numbered, backup, or additional chooser HTML files.
6. Tell the user the chooser file path and ask them to pick a sample by number or name.
7. When the user chooses a sample, create a complete style from that selected sample under `.styler/<style-name>/style.md` and `.styler/<style-name>/style.html`, following the `styler` skill's quality bar and output requirements.

## Chooser HTML Requirements

The chooser file must be standalone and open directly in a browser. It should contain a grid of 18 samples arranged as 6 columns by 3 rows on desktop, with responsive wrapping on smaller screens.

Each sample should include:

- A visible number from 01 to 18.
- A short memorable style name.
- A primitive visual specimen: a rectangular stage containing one panel element, with one button inside the panel.
- Enough variation in palette, contrast, radius, border language, typography, and button treatment to judge style diversity quickly.
- Embedded source context for the sample, so the selected direction can be reconstructed later.

Store the source contexts inside the HTML, preferably as:

```html
<script type="application/json" id="styler-choose-data">
[
  {
    "number": 1,
    "name": "Example Direction",
    "seed": "...",
    "palette_prompt": "...",
    "typography_prompt": "...",
    "layout_prompt": "...",
    "surface_prompt": "...",
    "motif_prompt": "...",
    "interaction_prompt": "...",
    "constraints": []
  }
]
</script>
```

Do not rely on remote fonts, CDNs, external images, or build steps. Use embedded CSS only.

## Creating The Final Style

When the user selects a sample:

1. Read `.styler/styler-choose.html` and recover the selected sample's embedded JSON context.
2. Treat the selected sample as the creative source of truth. Do not generate a new random direction unless the user asks for a fresh chooser.
3. Expand the selected direction into a complete style using the same deliverables as `styler`:
   - `.styler/<style-name>/style.md`
   - `.styler/<style-name>/style.html`
4. In `style.md`, record that the style came from `styler-choose`, include the selected sample number/name, and include the original seed/context.
5. Keep the final preview much richer than the chooser sample: include real app structure, navigation or toolbar, panels, buttons, forms or controls, list/table-like data, status states, responsive behavior, and at least one motif from the selected context.

## Guardrails

- The chooser is disposable and must always be overwritten at `.styler/styler-choose.html` on repeated use.
- Do not clutter `.styler/` with multiple chooser galleries.
- Keep chooser samples primitive; save detailed implementation effort for the user's chosen sample.
- Make the 18 options visibly diverse. If several generated contexts feel too similar, adapt one or more mini styles while preserving their recorded random context.
- Avoid defaulting to beige, generic slate, or purple-blue SaaS gradients unless the selected context explicitly demands it.
- Please don't make a square pattern on the background of the body and other elements.
