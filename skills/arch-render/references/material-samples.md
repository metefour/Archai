# Using the user's own material samples

Use when the user sends a photo of a real material (tile, stone slab,
fabric, wood veneer, carpet, paint swatch) and wants it in the render
exactly.

## 1. Check the sample photo (local, no Higgsfield)

Good sample photos are: taken straight on, even light, no glare or
reflections, the material fills most of the frame, in focus. Check and, if
needed, tell the user how to retake it:
- "Shoot straight down/at the sample in daylight near a window, no flash."
- "Fill the frame with the material; avoid shadows from your phone."
- "Put a ruler or a coin next to it, or tell me the real size
  (e.g. tile 60 × 120 cm, plank 20 cm wide)."
- For patterned stone or wood, a bigger piece (or two photos) shows the
  pattern repeat better.

## 2. Prepare the sample (local)

- Crop a clean patch (no background, no hand, no labels).
- Correct white balance (neutral grey-world or from a white area) and
  even out light falloff, so the colour is true.
- Keep a copy of the original for reference.
- Name it after the surface: `sample_surface03_floor.png`.

## 3. Assign it to a surface

Ask which numbered surface(s) the sample is for (from the surfaces
overlay), plus anything the photo can't show: real size, finish (matte,
honed, polished, satin), joint width and colour, laying pattern (stack,
running bond, herringbone, plank direction).

## 4. Generate

- Upload the sample automatically, like any input.
- Add it as an extra image reference and name its role in the prompt:
  "Image N is the exact material sample for surface <X> (<name>): match its
  colour, pattern, texture and scale (<real size>), finish <finish>,
  <joint/pattern details>. Do not change any other material."
- On an approved render, do it as an edit of that surface only, using the
  surface's mask (role `mask`) so nothing else changes.
- Check the result: colour and pattern scale against the sample (tile
  count across a known width, plank width vs door width).

## 5. Save to the material library

Store the prepared sample, its surface, real size and finish in the scene
card, so other views of the project reuse exactly the same material.
