# Enhance mode: the input is already a render

## First, identify the input type (every upload)

| Input type | Signs | Mission |
|---|---|---|
| **CAD viewport** | Flat colours or simple textures, no real shadows/GI, empty or white background, CAD interface | Render mode: turn the model into a photo (main workflow) |
| **Existing render** | Shadows, GI, reflections, finished materials and styling, but CG tells (too clean, flat or repeating textures, uniform LED glow, dead reflections) | **Enhance mode** (this file): make materials and light photoreal, change nothing in the design |
| **Real photo** | Lens noise, real clutter, imperfections | Ask what the user wants (restyle, retouch, day/night) |
| **2D plan** | Top-down linework | Plan mode (rendered plan) |

If the type is unclear, ask: "Is this a model view to render, or a finished
render to enhance?"

## Enhance mode mission

Keep the design exactly as it is: camera, framing, every object, sizes,
positions, colours, lighting design and mood. Only raise realism:
materials, reflections, light falloff, micro detail and photographic finish.
It is an enhancement, not a redesign.

## Workflow

1. **Size check** as usual (minimum 1500 px long side).
2. **Inventory the materials** you can see and note the CG tell for each,
   e.g. "marble: too uniform, repeating", "floor: no reflections",
   "LED: flat glow", "glass: no reflections".
3. **Ask three short questions** (skip any the user already answered):
   - Strength: Balanced (recommended) / Subtle / Strong.
   - Light mood: Keep as is (default) / slightly warmer / brighter and crisper.
   - Output: same ratio 2K preview (recommended) / same ratio 4K / other ratio.
4. **Upload automatically** (`upload-workflow.md`) and generate with the
   default model, `aspect_ratio: auto` to keep the original framing.
5. **Prompt pattern:**
   - "Enhance this <interior/exterior> render into a photorealistic
     architectural photograph. This is an enhancement, not a redesign."
   - "KEEP EXACTLY:" camera, framing, a list of every visible object, the
     lighting design and mood. "Do not add or remove anything."
   - "ENHANCE THE MATERIALS:" one line per material, fixing its CG tell
     (from the inventory) with real-world properties.
   - Look + camera + finish blocks from `realism.md` (Canon editorial
     interior for interiors, Canon architectural for exteriors).
6. **Check the result**: compare with the input for anything moved, added or
   removed (drift check), then the anti-CG check. If one area went wrong,
   fix it with a masked edit instead of regenerating everything.
7. Offer the 4K upscale once the user approves.
