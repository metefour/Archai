# Plan mode: 2D plans, elevations and sections

## What the skill makes

- **Rendered plan (strict)**: the same plan seen from above with realistic
  materials, furniture, soft shadows and light. Walls, openings, dimensions
  and room layout must not change. This is the default.
- **Rendered elevation / section (strict)**: the drawing with real
  materials, sky, landscape and shadows, same proportions and openings.
- **Perspective from a plan (concept only)**: a plan has no heights or
  facade information, so any perspective made from it invents those. Make
  it only when asked and label it clearly as **concept**, never as the
  design.

## Workflow

1. Image check (size, clutter: hide dimensions/text layers unless wanted).
2. Recognise rooms and zones locally (`segment_regions.py` + `poly`
   outlines) and number them: rooms, floor finishes, wet areas, outdoor
   areas. Send the overlay.
3. Ask per numbered zone: floor material, and furniture style if the plan
   has no furniture (keep furniture exactly where drawn if it has).
4. Generate with the default model, the plan as the first reference:
   "Turn this architectural floor plan into a photorealistic top-down
   rendered plan. Keep every wall, door, window and room exactly as drawn
   and the same scale and framing..." then materials per zone, soft daylight
   from one direction with soft shadows, "clean presentation style, no new
   walls or rooms, no text unless it is in the drawing".
5. Check: overlay the result's edges on the plan (`drift_check.py`) and
   compare room count and openings.
